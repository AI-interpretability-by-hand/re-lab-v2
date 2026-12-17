"""V2 · Shared keys and values in MHA, GQA and MQA"""
import json

import numpy as np


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def v2():
    """Patch one value under three KV sharing patterns and move a rotary key."""
    R = np.array([[0., -1.], [1., 0.]])
    u = np.sqrt(2.) * np.log(3.)
    Q = np.array([[u, 0.], [0., 0.], [u, 0.], [0., 0.]]) @ R.T
    K = np.array([[1., 0.], R @ np.array([1., 0.])])

    def weights(keys):
        scores = Q @ keys.T / np.sqrt(2.)
        a = np.exp(scores - scores.max(1, keepdims=True))
        return a / a.sum(1, keepdims=True)

    def patch(a, n_kv):
        # TODO group · See README.md for the exercise.
        group = todo("group")
        dv = np.zeros((n_kv, 2, 2))
        dv[0, 1, 0] = 4.
        return np.einsum("ht,htd->hd", a, dv[group])[:, 0]

    a = weights(K)
    copied = weights(K[[0, 0]])
    return dict(second_position=a[:, 1], mha=patch(a, 4), gqa=patch(a, 2),
                mqa=patch(a, 1), copied_key=copied[:, 1], copied_gqa=patch(copied, 2))


if __name__ == "__main__":
    print(json.dumps(v2(), default=lambda x: x.tolist(), indent=2, allow_nan=False))
