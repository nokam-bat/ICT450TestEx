# validation de mot de passe en TDD
les mdp doivent respecter les critères de sécurité.

**Format à respecter:** 
Écrire le test → Le faire échouer (Red) → Implémenter juste ce qu’il faut (Green) → Refactoriser si besoin (Refactor).

## critères de mot de passe:
* Contient au moins 8 caractères
* Contient au moins une lettre majuscule
* Contient au moins un chiffre
* Ne contient pas d’espaces

## Red - j'écris d'abord les tests
## Green - j'écris la fonction
`import re`
`re.search` 