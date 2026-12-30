
## Camisetas lisas de equipación (2026-12-28)

`Football > Maillot >` de Foot-Store y Sport is Good (Tiro, Estro, Squadra, Joma, Macron...) entra en Ropa
como `tshirt`; `is_team_shirt()` deja fuera las de club o selección (van en products.ts), los lotes, los
petos y las retro de Copa. Macron solo está en los feeds franceses: los nombres se traducen componiendo
modificadores en `gearText.ts` (`SUFFIXES`).

## Fichas que mezclaban dos productos (2026-12-30)

`merge_by_model` junta tiendas por nombre, y dos productos con el mismo nombre y color caían en una ficha
("Guantes Predator - Azul": IX3878 de 60 EUR y KA7786 de 12). `mine_gear.clash()` lo impide: otro código **y**
otra foto = otro producto. Con la misma foto no, porque en las marcas chicas el código cambia por talla; entre
tiendas ajenas solo en `CODE_BRANDS`. La oferta que no dice de cuál es va aparte y la junta su EAN.

- La URL se la queda la mitad con más ofertas de ayer (`build_entries(..., old)` aquí y en `refresh_boots.py`).
- `check_mixed.py` corre cada noche tras `attach_nocommission.py --gear`: prueba la guarda y cuenta las que quedan
  (solo avisa). Las que quedan son sobre todo EAN repetidos o códigos mal cargados por la tienda.
- En `attach_nocommission.py --gear`: un código Nike sin color ("IB4482") no se cuelga, ni tallas de niño en una
  bota de adulto.
- Camisetas: no entran. Su ficha lleva a propósito hincha, jugador y manga larga. Las de entrenamiento y
  prepartido sí mezclan colores (62 fichas el 2026-12-30), pendiente de decidir.
