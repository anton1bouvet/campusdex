# application

Les **cas d'usage** (une classe ou une fonction par action metier) et les
**ports** : les interfaces dont le métier a besoin, déclarées avec
`typing.Protocol`.

Un port se définit dans le vocabulaire du **domaine** :

```python
class LoanRepository(Protocol):
    def overdue_loans(self, member: MemberId) -> list[Loan]: ...
```

...et non dans celui du SGBD (`find(filter: dict)`). Si la signature de votre
port ressemble a celle de votre ORM, le port ne sert a rien.
