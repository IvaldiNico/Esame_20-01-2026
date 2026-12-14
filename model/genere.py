from dataclasses import dataclass

@dataclass
class Genere:
    id1 : int
    id2 : int
    n_genere: int

    def __str__(self):
        return f"{self.id1}, {self.id2}, {self.n_genere}"

    def __hash__(self):
        return hash(self.n_genere)