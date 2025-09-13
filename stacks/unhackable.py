from random import randint

# from here

class set(set):
    _global_seed = randint(1 << 59, 1 << 60)

    def __init__(self, iterable=None):
        self.seed = self.__class__._global_seed
        super().__init__()
        if iterable:
            self.update(iterable)

    def __iter__(self):
        for e in super().__iter__():
            yield e ^ self.seed

    def __contains__(self, key):
        return super().__contains__(key ^ self.seed)

    def add(self, key):
        super().add(key ^ self.seed)

    def update(self, iterable):
        for e in iterable:
            self.add(e)

    def remove(self, key):
        super().remove(key ^ self.seed)

    def discard(self, key):
        super().discard(key ^ self.seed)

    def copy(self):
        new = self.__class__()
        for e in self:
            new.add(e)
        return new

    def pop(self):
        return super().pop() ^ self.seed

    def clear(self):
        super().clear()

    def __or__(self, other):
        result = self.__class__()
        result.update(self)
        result.update(other)
        return result

    def __ror__(self, other):
        return self.__class__(other) | self

    def __ior__(self, other):
        self.update(other)
        return self

    def __and__(self, other):
        result = self.__class__()
        for e in self:
            if e in other:
                result.add(e)
        return result

    def __rand__(self, other):
        result = self.__class__()
        for e in other:
            if e in self:
                result.add(e)
        return result

    def __iand__(self, other):
        kept = [e for e in self if e in other]
        self.clear()
        self.update(kept)
        return self

    def __sub__(self, other):
        result = self.__class__()
        for e in self:
            if e not in other:
                result.add(e)
        return result

    def __rsub__(self, other):
        result = self.__class__()
        for e in other:
            if e not in self:
                result.add(e)
        return result

    def __isub__(self, other):
        for e in list(self):
            if e in other:
                self.discard(e)
        return self

    def __xor__(self, other):
        result = self.__class__()
        for e in self:
            if e not in other:
                result.add(e)
        for e in other:
            if e not in self:
                result.add(e)
        return result

    def __rxor__(self, other):
        return self.__xor__(other)

    def __ixor__(self, other):
        new = [e for e in self if e not in other]
        for e in other:
            if e not in self:
                new.append(e)
        self.clear()
        self.update(new)
        return self

# from here

class dict(dict):
    _global_seed = randint(1 << 59, 1 << 60)

    def __init__(self, *args, **kwargs):
        self.seed = self.__class__._global_seed
        super().__init__()
        if args or kwargs:
            self.update(*args, **kwargs)

    def __setitem__(self, key, value):
        super().__setitem__(key ^ self.seed, value)

    def __getitem__(self, key):
        return super().__getitem__(key ^ self.seed)

    def __delitem__(self, key):
        super().__delitem__(key ^ self.seed)

    def __contains__(self, key):
        return super().__contains__(key ^ self.seed)

    def get(self, key, default=None):
        return super().get(key ^ self.seed, default)

    def pop(self, key, *args):
        return super().pop(key ^ self.seed, *args)

    def popitem(self):
        masked_key, value = super().popitem()
        return masked_key ^ self.seed, value

    def clear(self):
        super().clear()

    def update(self, *args, **kwargs):
        for mapping in args:
            if hasattr(mapping, 'items'):
                iterable = mapping.items()
            else:
                iterable = mapping
            for k, v in iterable:
                self[k] = v
        for k, v in kwargs.items():
            self[k] = v

    def keys(self):
        for masked in super().keys():
            yield masked ^ self.seed

    def items(self):
        for masked, v in super().items():
            yield masked ^ self.seed, v

    def __iter__(self):
        return self.keys()

    def copy(self):
        new = self.__class__()
        for k, v in self.items():
            new[k] = v
        return new

    def __repr__(self):
        items = ', '.join(f'{k}: {v}' for k, v in self.items())
        return f'{self.__class__.__name__}({{{items}}})'
