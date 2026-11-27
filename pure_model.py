import json
import os
import numpy as np
import pandas as pd

class PureDecisionTree:
    def __init__(self, max_depth=12, classes=None):
        self.max_depth = max_depth
        self.classes_ = classes or []
        self.tree = None

    def _entropy(self, s):
        if len(s) == 0:
            return 0.0
        counts = s.value_counts()
        probs = counts / len(s)
        return -float(np.sum(probs * np.log2(probs + 1e-9)))

    def fit(self, data, features):
        self.tree = self._build(data, features, depth=0)

    def _build(self, data, features, depth):
        y = data['Disease']
        if len(y) == 0:
            return {'leaf': True, 'probs': {c: 1.0 / len(self.classes_) for c in self.classes_}, 'pred': self.classes_[0]}

        probs = {c: float((y == c).sum() / len(y)) for c in self.classes_}
        pred = str(y.mode().iloc[0])

        if len(y.unique()) <= 1 or depth >= self.max_depth or len(data) < 2:
            return {'leaf': True, 'probs': probs, 'pred': pred}

        best_gain = -1.0
        best_split = None
        current_ent = self._entropy(y)

        for col in features:
            if col in ['Age', 'Temperature']:
                candidates = np.percentile(data[col], [10, 25, 50, 75, 90])
                for v in candidates:
                    l = data[data[col] <= v]
                    r = data[data[col] > v]
                    if len(l) == 0 or len(r) == 0:
                        continue
                    pl = len(l) / len(data)
                    gain = current_ent - (pl * self._entropy(l['Disease']) + (1.0 - pl) * self._entropy(r['Disease']))
                    if gain > best_gain:
                        best_gain = gain
                        best_split = (col, float(v), '<=')
            else:
                for v in data[col].unique():
                    l = data[data[col] == v]
                    r = data[data[col] != v]
                    if len(l) == 0 or len(r) == 0:
                        continue
                    pl = len(l) / len(data)
                    gain = current_ent - (pl * self._entropy(l['Disease']) + (1.0 - pl) * self._entropy(r['Disease']))
                    if gain > best_gain:
                        best_gain = gain
                        best_split = (col, v, '==')

        if best_gain <= 0.0 or best_split is None:
            return {'leaf': True, 'probs': probs, 'pred': pred}

        col, val, op = best_split
        l = data[data[col] <= val] if op == '<=' else data[data[col] == val]
        r = data[data[col] > val] if op == '<=' else data[data[col] != val]

        if len(l) == 0 or len(r) == 0:
            return {'leaf': True, 'probs': probs, 'pred': pred}

        val_store = int(val) if isinstance(val, (int, np.integer)) else (float(val) if isinstance(val, (float, np.floating)) else str(val))
        return {
            'leaf': False,
            'col': col,
            'val': val_store,
            'op': op,
            'l': self._build(l, features, depth + 1),
            'r': self._build(r, features, depth + 1),
            'default_probs': probs
        }

    def predict_row(self, row, node=None):
        if node is None:
            node = self.tree
        if node['leaf']:
            return node['probs']
        feat = node['col']
        val = node['val']
        op = node['op']
        val_row = row[feat]
        cond = (float(val_row) <= float(val)) if op == '<=' else (str(val_row) == str(val))
        next_n = node['l'] if cond else node['r']
        return self.predict_row(row, next_n)


class VeterinaryEnsembleModel:
    """
    Pure Python & NumPy Random Forest Classifier.
    Requires ZERO external C/C++ DLLs, completely immune to Windows Defender / WDAC Application Control DLL blocks.
    """
    def __init__(self, n_estimators=7, max_depth=12):
        self.n_estimators = n_estimators
        self.max_depth = max_depth
        self.classes_ = []
        self.trees = []
        self.features = []

    def fit(self, df):
        self.classes_ = sorted(df['Disease'].unique().tolist())
        self.features = [c for c in df.columns if c != 'Disease']
        self.trees = []

        for i in range(self.n_estimators):
            sample = df.sample(frac=0.92, replace=True, random_state=i * 7).reset_index(drop=True)
            tree = PureDecisionTree(max_depth=self.max_depth, classes=self.classes_)
            tree.fit(sample, self.features)
            self.trees.append(tree)

    def predict_proba(self, X_df):
        all_probs = []
        for _, row in X_df.iterrows():
            row_p = {c: 0.0 for c in self.classes_}
            for tree in self.trees:
                p = tree.predict_row(row)
                for c in self.classes_:
                    row_p[c] += p.get(c, 0.0)
            tot = sum(row_p.values()) + 1e-9
            all_probs.append([row_p[c] / tot for c in self.classes_])
        return np.array(all_probs)

    def predict(self, X_df):
        probs = self.predict_proba(X_df)
        preds = [self.classes_[i] for i in np.argmax(probs, axis=1)]
        return np.array(preds)

    def save(self, filepath):
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        data = {
            'classes': self.classes_,
            'features': self.features,
            'n_estimators': self.n_estimators,
            'trees': [t.tree for t in self.trees]
        }
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)

    @classmethod
    def load(cls, filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        model = cls(n_estimators=data['n_estimators'])
        model.classes_ = data['classes']
        model.features = data['features']
        model.trees = []
        for tree_dict in data['trees']:
            t = PureDecisionTree(classes=model.classes_)
            t.tree = tree_dict
            model.trees.append(t)
        return model
