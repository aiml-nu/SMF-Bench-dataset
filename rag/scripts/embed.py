"""Embed rag/chunks.jsonl with Qwen3-Embedding-0.6B (last-token pooling, L2-normalised) -> rag/emb_chunks.npy (float16).
usage: ~/vllmenv/bin/python -I embed.py [--limit N] [--device cpu|cuda] [--threads N]
Resumable: embeddings are written in parts under rag/emb_parts/."""
import sys, os, json, time
import numpy as np, torch
from transformers import AutoTokenizer, AutoModel
KB = os.environ.get('SMF_KB', 'smf_kb')
M = os.environ.get('SMF_EMB_MODEL', 'Qwen/Qwen3-Embedding-0.6B')
a = sys.argv
LIMIT = int(a[a.index('--limit') + 1]) if '--limit' in a else None
DEV = a[a.index('--device') + 1] if '--device' in a else 'cpu'
torch.set_num_threads(int(a[a.index('--threads') + 1]) if '--threads' in a else 48)
BS, PART, MAXLEN = 16, 1024, 1024


def load_model():
    tok = AutoTokenizer.from_pretrained(M, padding_side='left')
    mod = AutoModel.from_pretrained(M, torch_dtype=torch.float32 if DEV == 'cpu' else torch.float16).to(DEV).eval()
    return tok, mod


@torch.inference_mode()
def encode(texts, tok, mod):
    out = []
    for i in range(0, len(texts), BS):
        b = tok(texts[i:i + BS], padding=True, truncation=True, max_length=MAXLEN, return_tensors='pt').to(DEV)
        h = mod(**b).last_hidden_state[:, -1]          # left padding -> last position is the last real token
        out.append(torch.nn.functional.normalize(h.float(), dim=-1).cpu().numpy())
    return np.concatenate(out).astype(np.float16)


if __name__ == '__main__':
    texts = [json.loads(l)['text'] for l in open(os.path.join(KB, 'rag', 'chunks.jsonl'))][:LIMIT]
    pdir = os.path.join(KB, 'rag', 'emb_parts'); os.makedirs(pdir, exist_ok=True)
    tok, mod = load_model()
    t0 = time.time()
    for s in range(0, len(texts), PART):
        p = os.path.join(pdir, f'{s:06d}.npy')
        if not os.path.exists(p):
            np.save(p, encode(texts[s:s + PART], tok, mod))
            print(f'{min(s + PART, len(texts))}/{len(texts)}  {time.time() - t0:.0f}s', flush=True)
    if LIMIT is None:
        np.save(os.path.join(KB, 'rag', 'emb_chunks.npy'),
                np.concatenate([np.load(os.path.join(pdir, f'{s:06d}.npy')) for s in range(0, len(texts), PART)]))
        print('saved', len(texts))
