# Sources des rapports annuels

Documents d'enregistrement universel (DEU) portant sur l'exercice 2025, en français, téléchargés depuis les sites officiels des sociétés. Les PDF restent hors de Git (`data/pdfs/`).

| Société | Secteur | Fichier | Titre exact du document | Exercice | URL officielle | Téléchargé le | Pages |
|---|---|---|---|---|---|---|---|
| Schneider Electric | Équipements électriques | `schneider_2025.pdf` | Document d'Enregistrement Universel 2025 – Rapport Financier et Développement Durable | 2025 | https://download.se.com/files?p_Doc_Ref=2025-DEU&p_enDocType=Institutional+Document (page : https://www.se.com/fr/fr/download/document/2025-DEU/) | 2026-12-08 | 640 |
| TotalEnergies | Énergie | `totalenergies_2025.pdf` | Document d'enregistrement universel 2025 incluant le rapport financier annuel | 2025 | https://totalenergies.com/system/files/documents/totalenergies_document-enregistrement-universel-2025_2026_fr.pdf | 2026-12-08 | 666 |
| LVMH | Luxe | `lvmh_2025.pdf` | Document d'enregistrement universel 2025, incluant le rapport de durabilité (CSRD) | 2025 | https://lvmh-com.cdn.prismic.io/lvmh-com/aczoaJGXnQHGZKQt_Documentd%27enregistrementuniversel2025.pdf (lien de la page : https://www.lvmh.com/fr/actionnaires) | 2026-12-08 | 492 |
| BNP Paribas | Banque | `bnpparibas_2025.pdf` | Document d'enregistrement universel et rapport financier annuel 2025 | 2025 | https://invest.bnpparibas/document/document-d-enregistrement-universel-et-rapport-financier-annuel-2025-pdf | 2026-12-08 | 936 |
| Safran | Aéronautique | `safran_2025.pdf` | Document d'enregistrement universel 2025 intégrant le rapport financier annuel (dépôt AMF n° D.26-0154) | 2025 | https://www.safran-group.com/fr/download/media/450818 | 2026-12-08 (à la main) | 540 |

## Notes

- **Airbus remplacé par Safran** : Airbus ne publie plus de DEU depuis l'exercice 2023. Pour 2025, son site ne propose que le rapport du conseil et les états financiers, en anglais.
- **Safran** : le site renvoie une erreur 403 aux téléchargements automatisés (protection anti-robot). Le fichier officiel `SAFRAN_DEU_2025_FR_PDF MEL_0204.pdf` (12 194 844 octets) a donc été téléchargé à la main dans un navigateur, puis renommé en `safran_2025.pdf`. Sur le site, la version anglaise porte presque le même nom (`…_US_PDF…`) : bien prendre le lien `/fr/`. La base BDIF de l'AMF ne propose que la fiche de dépôt (1 page) et le paquet ESEF, pas ce PDF.
- **LVMH** : le PDF est hébergé sur le CDN du site (`lvmh-com.cdn.prismic.io`). Le lien vient de la page officielle https://www.lvmh.com/fr/actionnaires.
- **TotalEnergies** : les métadonnées du PDF indiquent une date de création au 22 septembre 2026. Le texte indique un dépôt à l'AMF le 27 mars 2026. Le fichier publié a donc probablement été régénéré depuis.
- **BNP Paribas** : trois amendements ont été publiés depuis (30 avril, 5 août et 28 octobre 2026). Seul le DEU initial est utilisé.
- Chaque fichier a été ouvert avec PyMuPDF 2.2 : aucun n'est chiffré, et tous mentionnent « Document d'enregistrement universel » et l'exercice 2025 sur leurs premières pages.
