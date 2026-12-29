# Ducati — Fisica in moto

Appunti e grafici di supporto per la visita laboratoriale Ducati.

> I grafici in `assets/` sono solo simulazioni fatte al volo con Python per vedere come cambiano i numeri, non misure prese lì.

## Cosa c'è nella repo

- `src/urto_1d.py`: prove di $m_2/m_1$ per l'urto elastico 1D.
- `src/curva_limite.py`: controllo teorico su $v_{\max}$ in curva al variare di $r$ e $\mu_s$.
- `assets/urto_1d.png`: grafico dell'urto 1D.
- `assets/curva_limite(2).png`: grafico della curva (asciutto/bagnato).

---

## 1. Urti sul tavolo

### Cosa abbiamo visto
Due masse diverse ($m_1$ più leggera, $m_2$ più pesante) su un piano con attrito, fatte scontrare in 1D e in 2D. Si è visto anche che, a parità di spinta/forza, la massa più leggera si fermava prima. Quindi il modello ideale serve solo come prima lettura dell'urto, non come bilancio perfetto.

### Formule
Quantità di moto totale prima e dopo uguale:

$$\vec{p}_i = m_1 \vec{v}_{1,i} + m_2 \vec{v}_{2,i} = m_1 \vec{v}_{1,f} + m_2 \vec{v}_{2,f} = \vec{p}_f$$

- **1D elastico** (si conservano $\vec{p}$ e $K = \frac{1}{2}mv^2$):
  $$v_{1,f} = \frac{(m_1 - m_2)v_{1,i} + 2m_2 v_{2,i}}{m_1 + m_2}, \qquad v_{2,f} = \frac{(m_2 - m_1)v_{2,i} + 2m_1 v_{1,i}}{m_1 + m_2}$$
- **1D anelastico totale** (restano attaccati, $K$ non si conserva):
  $$v_f = \frac{m_1 v_{1,i} + m_2 v_{2,i}}{m_1 + m_2}$$
- **2D** (scomponi sugli assi):
  $$x:\quad m_1 v_{1,i}\cos\alpha_1 + m_2 v_{2,i}\cos\alpha_2 = m_1 v_{1,f}\cos\beta_1 + m_2 v_{2,f}\cos\beta_2$$
  $$y:\quad m_1 v_{1,i}\sin\alpha_1 + m_2 v_{2,i}\sin\alpha_2 = m_1 v_{1,f}\sin\beta_1 + m_2 v_{2,f}\sin\beta_2$$

### Grafico
![Urto elastico 1D](assets/urto_1d.png)

Se $m_2$ è molto più grande di $m_1$, quella leggera rimbalza indietro quasi come contro un muro e quella pesante si muove pochissimo.

---

## 2. Moto in curva

### Cosa abbiamo visto
Più stringi la curva o più vai veloce, più devi piegare. Per far partire la piega verso l'interno dai un colpetto di manubrio dall'altra parte (controsterzo); poi la spinta laterale dell'asfalto fa il resto.

### Formule
- Accelerazione centripeta:
  $$a_c = \frac{v^2}{r}$$
- Piega ideale:
  $$\tan\theta = \frac{v^2}{rg}$$
- **Extra fuori lab (non misurato):** limite di aderenza
  $$\frac{v^2}{rg} \le \mu_s \implies v_{\max} = \sqrt{\mu_s r g}$$

### Grafico
![Velocità limite in curva](assets/curva_limite%20(2).png)

Confronto teorico tra asciutto ($\mu_s = 0{,}9$) e bagnato ($\mu_s = 0{,}4$): sul bagnato il limite scende subito e, siccome c'è la radice quadrata, non raddoppia raddoppiando il raggio.

---

## Script
I PNG sono generati dagli script in `src/` (non serve farli girare per leggere questa pagina).
