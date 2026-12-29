# Fisica in moto — Ducati

Relazione di supporto e script Python per le esperienze viste in visita laboratoriale Ducati (3ª superiore — Liceo Scientifico, Scienze Applicate).

> Nota: i grafici in `assets/` sono simulazioni numeriche (non misure sperimentali prese durante la visita) e servono per visualizzare come cambiano le grandezze al variare dei parametri.

## Struttura della repository

- `src/urto_1d.py` — sweep del rapporto di massa $m_2/m_1$ per l'urto elastico 1D.
- `src/curva_limite.py` — estensione teorica sul limite di velocità in curva al variare del raggio $r$ e dell'attrito $\mu_s$.
- `assets/urto_1d.png` — grafico generato da `src/urto_1d.py`.
- `assets/curva_limite.png` — grafico generato da `src/curva_limite.py`.

---

## Esperienza 1: Il tavolo e le due masse

### Cosa abbiamo osservato
Due masse diverse ($m_1$ più leggera, $m_2$ più pesante) libere di muoversi su un piano quasi privo di attrito, fatte scontrare in 1D e in 2D. Senza vincoli verticali che interferiscono sul bilancio orizzontale e con resistenza superficiale ridotta, durante l'urto il sistema si approssima come isolato.

### Formule
Conservazione della quantità di moto totale (senza forze esterne risultanti sul piano):

$$\vec{p}_i = m_1 \vec{v}_{1,i} + m_2 \vec{v}_{2,i} = m_1 \vec{v}_{1,f} + m_2 \vec{v}_{2,f} = \vec{p}_f$$

- **Urto 1D elastico** (si conservano $\vec{p}$ e energia cinetica $K = \frac{1}{2}mv^2$):
  $$v_{1,f} = \frac{(m_1 - m_2)v_{1,i} + 2m_2 v_{2,i}}{m_1 + m_2}, \qquad v_{2,f} = \frac{(m_2 - m_1)v_{2,i} + 2m_1 v_{1,i}}{m_1 + m_2}$$
- **Urto 1D completamente anelastico** (i corpi restano uniti, $K$ non si conserva):
  $$v_f = \frac{m_1 v_{1,i} + m_2 v_{2,i}}{m_1 + m_2}$$
- **Urto 2D** (scomposizione lungo gli assi):
  $$x:\quad m_1 v_{1,i}\cos\alpha_1 + m_2 v_{2,i}\cos\alpha_2 = m_1 v_{1,f}\cos\beta_1 + m_2 v_{2,f}\cos\beta_2$$
  $$y:\quad m_1 v_{1,i}\sin\alpha_1 + m_2 v_{2,i}\sin\alpha_2 = m_1 v_{1,f}\sin\beta_1 + m_2 v_{2,f}\sin\beta_2$$

### Grafico e lettura
![Urto elastico 1D](assets/urto_1d.png)

Quando $m_2$ è molto più grande di $m_1$, la massa leggera inverte la velocità in modo netto mentre la massa pesante varia poco.

---

## Esperienza 2: La motocicletta in curva

### Cosa abbiamo osservato
Più la curva è stretta o più la velocità sale, più la moto deve piegarsi. Dal punto di vista della guida, per far partire l'inclinazione verso l'interno si usa un breve colpetto di manubrio nella direzione opposta (**controsterzo**); poi la spinta laterale dell'asfalto genera l'accelerazione centripeta che chiude la traiettoria.

### Formule
- Accelerazione centripeta:
  $$a_c = \frac{v^2}{r}$$
- Angolo di piega ideale (bilancio tra spinta centripeta $F_c = m v^2/r$ e peso $P = mg$):
  $$\tan\theta = \frac{v^2}{rg}$$
- **Estensione teorica (non misurata in lab) — limite di aderenza:**
  $$\frac{v^2}{rg} \le \mu_s \implies v_{\max} = \sqrt{\mu_s r g}$$

### Grafico e lettura
![Velocità limite in curva](assets/curva_limite.png)

Confronto puramente teorico tra asfalto asciutto ($\mu_s = 0{,}9$) e bagnato ($\mu_s = 0{,}4$): a parità di raggio $r$, sul bagnato la velocità massima cala e la crescita con la radice quadrata significa che il margine non raddoppia raddoppiando il raggio.

---

## Come eseguire gli script

```bash
mkdir -p assets
python src/urto_1d.py
python src/curva_limite.py
