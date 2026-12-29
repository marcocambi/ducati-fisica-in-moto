# Fisica in moto — Esperienze laboratoriali Ducati

Relazione per l'attività **Fisica in moto: dal laboratorio alla teoria**.

> **Nota metodologica:** i grafici in `assets/` sono **simulazioni Python qualitative** (non misure o telemetria Ducati) e servono per confrontare l'andamento teorico con ciò che abbiamo osservato.

| Informazione | Dettaglio |
| :--- | :--- |
| **Contesto** | Visita laboratoriale Ducati — analisi tra modello ideale e condizioni reali |
| **Esperienze** | Il tavolo e le due masse · La motocicletta in curva |
| **Gruppo** | Marco Cambi, Giacomo Bagnoli, Francesco Battaglia, Guido Brotini, Raul Riku |
| **Codice** | `esperienza_ducati.py` (genera i 6 PNG in `assets/`) |

---

## Indice
1. [Presentazione delle esperienze](#1-presentazione-delle-esperienze)
2. [Collegamento con la teoria fisica](#2-collegamento-con-la-teoria-fisica)
3. [Conclusione](#3-conclusione)
4. [Struttura del repository](#4-struttura-del-repository)

---

## 1. Presentazione delle esperienze

Abbiamo scelto due prove della visita, tenendo sempre separato il conto pulito da quello che succede davvero:

* **Il tavolo e le due masse:** due cubi liberi (niente fili o attacchi), uno di legno ($m_1$) e uno di metallo più pesante ($m_2$), su un tavolo normale con attrito.
  * **Stessa forza:** il legno sembra più leggero, il metallo, causa inerzia, è più pesante da spostare.
  * **Stessa velocità iniziale:** per farli partire circa uguali servono spinte diverse; con l'attrito sul piano il cubo leggero perde velocità in fretta e si ferma prima.
  * **Urti frontali e obliqui:** rimbalzo netto del cubo leggero, deviazioni in 2D e perdite evidenti rispetto a un conto "perfetto".
* **La motocicletta in curva:** una moto vera con le ruote legate e sospese (senza cavalletto) e un compagno seduto sopra. Girando il manubrio a sinistra si tende a cadere/inclinare a destra, e viceversa: si vede bene l'innesco del controsterzo.

---

## 2. Ora uno sguardo alle formule

### Esperienza 1 — Il tavolo e le due masse

| Legge / Modello | Relazione | Lettura in laboratorio |
| :--- | :--- | :--- |
| **2ª legge di Newton** | $\vec{F}_{\text{tot}} = m\vec{a}$ | A parità di forza, più massa hai ($m$ in $\text{kg}$) e meno acceleri. |
| **Quantità di moto** | $\vec{p} = m\vec{v}$, $\quad \vec{p}_i = \vec{p}_f$ | Senza spinte esterne si conserva, ma l'attrito sul piano riduce i bilanci. |
| **Urto 2D** | Proiezioni su $x$ e $y$ | Vale lo stesso bilancio, ma attrito e urti non elastici tagliano rimbalzo e spazio. |

**Urto 1D elastico ideale (riferimento teorico):**

$$v_{1,f} = \frac{(m_1 - m_2)v_{1,i} + 2m_2 v_{2,i}}{m_1 + m_2}, \qquad v_{2,f} = \frac{(m_2 - m_1)v_{2,i} + 2m_1 v_{1,i}}{m_1 + m_2}$$

<details>
<summary><strong>Figure — Esperienza 1</strong></summary>

![Schema dei cubi sul tavolo](assets/schema_cubi_tavolo.png)
*I due cubi liberi sul piano con attrito: differenza di massa e di risposta alla mano.*

![Spinta e arresto dei cubi](assets/cubi_spinta_arresto.png)
*Confronto qualitativo tra stessa forza (a = F/m) e stessa v0 (tempi e spazi indicativi).*

![Urti frontale e obliquo](assets/urti_frontale_obliquo.png)
*Rimbalzo con perdite nell'urto frontale e deviazione angolare in quello obliquo.*

</details>

### Esperienza 2 — La motocicletta in curva

| Grandezza / Modello | Formula | Note |
| :--- | :--- | :--- |
| **Accelerazione centripeta** | $a_c = \dfrac{v^2}{r}$ | Cresce col quadrato di $v$ ($\text{m/s}$) e cala se il raggio $r$ ($\text{m}$) è più largo. |
| **Angolo di piega ideale** | $\tan\theta = \dfrac{v^2}{rg}$ | Lega inclinazione $\theta$, velocità e raggio con $g = 9{,}81\text{ m/s}^2$. |
| **Limite di aderenza** *(extra, non in lab)* | $v_{\max} = \sqrt{\mu_s r g}$ | La radice mostra che il margine non raddoppia lineare; $\mu_s$ cambia tutto. |

<details>
<summary><strong>Figure — Esperienza 2</strong></summary>

![Controsterzo sulla moto](assets/controsterzo_moto.png)
*Sterzo da un lato, inclinazione dall'altro: schema di quello che abbiamo visto sulla moto sospesa.*

![Accelerazione centripeta e angolo di piega](assets/curva_centripeta_piega.png)
*Come crescono a_c e θ al variare di v tenendo fisso il raggio.*

![Limite di aderenza in curva](assets/curva_limite_aderenza.png)
*Extra fuori visita: confronto indicativo tra asfalto asciutto e bagnato.*

</details>

---

## 3. Conclusione

Quello che ti resta in testa è che la fisica non è solo fare i conti a fine capitolo: l'inerzia, l'attrito e il controsterzo li vedi subito, ma poi serve non confondere una simulazione con una misura.

---

## 4. Struttura del repository

```text
.
├── README.md
├── esperienza_ducati.py
└── assets/
    ├── controsterzo_moto.png
    ├── cubi_spinta_arresto.png
    ├── curva_centripeta_piega.png
    ├── curva_limite_aderenza.png
    ├── schema_cubi_tavolo.png
    └── urti_frontale_obliquo.png
