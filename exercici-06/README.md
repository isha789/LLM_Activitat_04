

# Exercici 6: num_predict i tokens

**Objectiu:** entendre que el model compta en **tokens**, no en paraules, i que podem limitar la longitud de la resposta.

**Predicció (abans de començar):** si limiteu la resposta a 20 tokens, el model farà una resposta més curta o quedarà tallada?

**La vostra predicció:**
Crec que amb `num_predict` 20 el model generarà una resposta molt curta i pot quedar tallada abans d'acabar la frase.

1. **Actualitzeu `lab.py`:** afegiu l'opció `--num_predict` (va dins d'`options` i només s'ha d'enviar si s'indica) i feu que, després de cada resposta, l'script imprimeixi el nombre de tokens generats (el camp `eval_count` de la resposta d'Ollama). **Comproveu** que el valor surt després de cada resposta: `python lab.py "Hola" --vegades 1 --temperature 0 --seed 1 --num_predict 10` ha de mostrar `seed` i `num_predict` entre les opcions i, després de la resposta, els tokens generats.
2. Feu aquest prompt amb temperatura 0 i tres límits de tokens diferents: 20, 200 i sense límit (`-1`):

   ```powershell
   $prompt = "Explica què és una xarxa neuronal."
   python lab.py $prompt --vegades 1 --temperature 0 --num_predict 20
   python lab.py $prompt --vegades 1 --temperature 0 --num_predict 200
   python lab.py $prompt --vegades 1 --temperature 0 --num_predict -1
   ```

3. A cada resposta, compareu el nombre de tokens generats (`eval_count`) amb el nombre de paraules de la resposta.

### Comparació de tokens i paraules

| num_predict | Tokens generats | Paraules aproximades |
| :- | :- | :- |
| 20 | No es mostra | 11 |
| 200 | 200 | 100 |
| -1 | 1186 | 428 |

Els resultats mostren que el nombre de tokens no coincideix
amb el nombre de paraules. Amb 200 tokens, el model ha
generat aproximadament 100 paraules, mentre que sense límit
ha generat 1186 tokens i aproximadament 428 paraules.
Això passa perquè els tokens poden representar paraules
completes, parts de paraules o signes de puntuació.

## Preguntes

1. Què passa amb la resposta quan `num_predict` és 20?

   **Resposta:**
Amb num_predict 20, el model genera una resposta molt curta i queda tallada abans d'acabar la frase. No arriba a explicar què és una xarxa neuronal.

2. Compareu el començament de la resposta amb `num_predict` 200 i sense límit. El model «sap» que té un límit o simplement es talla? Com aconseguiríeu una resposta curta però completa?

   **Resposta:**
Les dues respostes comencen de la mateixa manera. Amb 200 tokens, la resposta queda tallada durant l'explicació, mentre que sense límit genera una resposta més completa. El model no sembla adaptar l'explicació al límit, sinó que simplement es talla. Per aconseguir una resposta curta però completa, li demanaria al prompt que respongui en dues o tres frases.

3. El valor d'`eval_count` coincideix amb el nombre de paraules? Per què creieu que no?

   **Resposta:**
No, eval_count no coincideix amb el nombre de paraules. Això passa perquè el model compta tokens, que poden ser paraules completes, parts de paraules o signes de puntuació. Per això, el nombre de tokens pot ser diferent del nombre de paraules.

4. En quin cas us interessaria limitar els tokens d'una resposta (cost, temps, interfície)?

   **Resposta:**
Limitaria els tokens en un chatbot o una aplicació mòbil per obtenir respostes més curtes, reduir el temps de generació i el cost del processament. També ajudaria a mostrar respostes que ocupin menys espai a la pantalla.

