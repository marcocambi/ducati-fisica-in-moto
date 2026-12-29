# Ducati — Fisica in moto

Relazione e simulazioni di supporto per la visita laboratoriale Ducati.

> Nota: i grafici in `assets/` sono simulazioni Python (non misure prese in laboratorio) e servono a confrontare l'andamento teorico.

## File nella cartella
- `src/urto_1d.py` — simulazione dell'urto elastico 1D al variare del rapporto di massa $m_2 / m_1$ (e confronto con lancio parallelo).
- `src/curva_limite.py` — simulazione della velocità limite in curva $v_{\max}$ (in $\text{m/s}$) su asfalto asciutto e bagnato.
- `assets/urto_1d.png` — grafico dell'urto 1D.
- `assets/curva_limite.png` — grafico della velocità limite in curva.

---

## 1. Il tavolo e le due masse
Due masse ($m_1$ più leggera, $m_2$ più pesante) su un piano dove **ovviamente c'era attrito**: a parità di spinta, quella più leggera si ferma prima. Durante l'urto il modello ideale resta solo una prima lettura:

- **Conservazione della quantità di moto:** $\vec{p}_i = \vec{p}_f$
- **Urto 1D elastico:** $v_{1,f} = \frac{(m_1 - m_2)v_{1,i} + 2m_2 v_{2,i}}{m_1 + m_2}$, $\quad v_{2,f} = \frac{(m_2 - m_1)v_{2,i} + 2m_1 v_{1,i}}{m_1 + m_2}$
- **Urto 1D anelastico totale:** $v_f = \frac{m_1 v_{1,i} + m_2 v_{2,i}}{m_1 + m_2}$

![Urto elastico 1D](assets/urto_1d.png)

**Lettura del confronto:** quando $m_2$ è molto più grande di $m_1$, la massa leggera inverte di più il moto mentre la massa pesante cambia poco.

---

## 2. La motocicletta in curva
Più la curva è stretta o più la velocità sale, più la moto si inclina; il controsterzo fa partire la piega e l'asfalto fornisce la spinta centripeta.

- **Accelerazione centripeta:** $a_c = \frac{v^2}{r}$
- **Angolo di piega ideale:** $\tan\theta = \frac{v^2}{rg}$
- **Limite di aderenza (estensione teorica fuori lab):** $v_{\max} = \sqrt{\mu_s r g}$ (in $\text{m/s}$)

![Velocità limite in curva](assets/curva_limite.png)

**Lettura del confronto:** asfalto asciutto ($\mu_s = 0{,}9$) contro bagnato ($\mu_s = 0{,}4$). Sul bagnato il limite scende subito e, per via della radice quadrata, non raddoppia raddoppiando il raggio.
