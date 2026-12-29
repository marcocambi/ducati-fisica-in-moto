# Fisica in moto — Ducati

Relazione di supporto (insieme a PPTX/PDF) per **Fisica in moto: dal laboratorio alla teoria** — 3ª Scienze Applicate, Liceo Marconi.

> I grafici in `assets/` sono simulazioni Python qualitative (non dati presi in Ducati): servono solo per vedere come si muovono le grandezze rispetto a quello che abbiamo notato.

## Gruppo
* Marco Cambi
* Giacomo Bagnoli
* Francesco Battaglia
* Guido Brotini
* Raul Riku

---

## 1. Presentazione delle esperienze

Abbiamo preso due prove della visita, tenendo sempre separato il modello pulito da quello che succede davvero:

1. **Il tavolo e le due masse:** due cubi liberi (niente fili o attacchi), uno di legno ($m_1$) e uno di metallo più pesante ($m_2$), su un tavolo normale con attrito.
   * **Stessa forza:** il legno accelera di più, il metallo fa più fatica a muoversi.
   * **Stessa velocità iniziale:** per farli partire circa uguali servono spinte diverse; con l'attrito sul piano il cubo leggero perde velocità in fretta e si ferma prima.
   * **Urti frontali e obliqui:** rimbalzo netto del cubo leggero, deviazioni in 2D e perdite evidenti rispetto a un conto "perfetto".
2. **La motocicletta in curva:** una moto vera con le ruote legate e sospese (senza cavalletto) e un compagno seduto sopra. Girando il manubrio a sinistra si tende a cadere/inclinare a destra, e viceversa: si vede bene l'innesco del controsterzo.

---

## 2. Collegamento con la teoria

### Esperienza 1 — Il tavolo e le due masse
* **2ª legge di Newton:** $\vec{F}_{\text{tot}} = m\vec{a}$ — a parità di forza, più massa hai ($m$ in $\text{kg}$) e meno acceleri.
* **Quantità di moto e urti:** $\vec{p} = m\vec{v}$, che in assenza di spinte esterne si conserva ($\vec{p}_i = \vec{p}_f$). Nell'urto 1D elastico ideale:
  $$v_{1,f} = \frac{(m_1 - m_2)v_{1,i} + 2m_2 v_{2,i}}{m_1 + m_2}, \qquad v_{2,f} = \frac{(m_2 - m_1)v_{2,i} + 2m_1 v_{1,i}}{m_1 + m_2}$$
* **Urto 2D:** vale lo stesso bilancio su $x$ e $y$, ma sul tavolo reale attrito e urti non elastici tagliano via sia rimbalzo che spazio.

![Schema dei cubi sul tavolo](assets/schema_cubi_tavolo.png)
*I due cubi liberi sul piano con attrito: differenza di massa e di risposta alla mano.*

![Spinta e arresto dei cubi](assets/cubi_spinta_arresto.png)
*Confronto qualitativo tra stessa forza ($a = F/m$) e stessa $v_0$ (tempi e spazi indicativi).*

![Urti frontale e obliquo](assets/urti_frontale_obliquo.png)
*Rimbalzo con perdite nell'urto frontale e deviazione angolare in quello obliquo.*

### Esperienza 2 — La motocicletta in curva
* **Accelerazione centripeta:** $a_c = \frac{v^2}{r}$ — sale col quadrato della velocità $v$ ($\text{m/s}$) e cala se il raggio $r$ ($\text{m}$) è più largo.
* **Angolo di piega ideale:** $\tan\theta = \frac{v^2}{rg}$ — lega inclinazione $\theta$, velocità e raggio con $g = 9{,}81\text{ m/s}^2$.
* **Limite di aderenza** *(non fatto in lab, solo extra)*: $v_{\max} = \sqrt{\mu_s r g}$ — la radice fa capire che il margine non raddoppia lineare, e il coefficiente $\mu_s$ cambia tutto.

![Controsterzo sulla moto](assets/controsterzo_moto.png)
*Sterzo da un lato, inclinazione dall'altro: schema di quello che abbiamo visto sulla moto sospesa.*

![Accelerazione centripeta e angolo di piega](assets/curva_centripeta_piega.png)
*Come crescono $a_c$ e $\theta$ al variare di $v$ tenendo fisso il raggio.*

![Limite di aderenza in curva](assets/curva_limite_aderenza.png)
*Extra fuori visita: confronto indicativo tra asfalto asciutto e bagnato.*

---

## 3. Conclusione

Quello che ti resta in testa è che la fisica non è solo fare i conti a fine capitolo: l'inerzia, l'attrito e il controsterzo li vedi subito, ma poi serve non confondere una simulazione con una misura.

Struttura repo: `README.md`, `esperienza_ducati.py`, `assets/` (6 PNG).
