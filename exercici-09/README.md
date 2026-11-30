# Exercici 9: la mida del model

**Objectiu:** comparar un model petit i un de més gran amb els mateixos prompts i la mateixa configuració.

**Predicció (abans de començar):** en què creieu que es notarà més la diferència entre el model petit i el gran?

**La vostra predicció:**
Crec que el model gran (`gemma3:4b`) donarà respostes més correctes i detallades, especialment en els càlculs i les explicacions. El model petit (`gemma3:1b`) probablement serà més ràpid, però pot cometre més errors.

1. Descarregueu la versió d'1B paràmetres (la de 4B ja la teniu de la Preparació):

   ```
   ollama pull gemma3:1b
   ```

2. **Actualitzeu `lab.py`:** demaneu al model aquests dos canvis:
   - `--model`: el model que es fa servir (per defecte, `gemma3:4b`).
   - Després de cada resposta, imprimeix els **tokens per segon**: `eval_count / eval_duration * 1e9` (`eval_duration` és en nanosegons).

   *Pista:* després de cada resposta ha de sortir una línia nova amb els tokens per segon, calculada amb els camps `eval_count` i `eval_duration` de la resposta d'Ollama (que no mesuri el temps ell mateix).

3. **Comproveu-ho** amb aquesta ordre:

   ```powershell
   python lab.py "Hola" --vegades 1 --temperature 0 --num_predict 10 --model gemma3:1b
   ```

   Ha de mostrar els tokens generats, `prompt_eval_count` **i** els tokens per segon. Si en falta alguna cosa de les anteriors, demaneu-li al model que la recuperi.

4. Feu els quatre prompts a cada model, amb temperatura 0. Aquest bucle de PowerShell ho fa tot d'una vegada (8 execucions):

   ```powershell
   $prompts = @(
       "Quantes lletres «r» hi ha a la paraula «strawberry»?",
       "Quantes lletres «r» hi ha a la paraula «ferrocarril»?",
       "Escriu una frase en català sobre Barcelona.",
       "Quant fa 17 × 23? Explica-ho pas a pas."
   )
   foreach ($model in "gemma3:1b", "gemma3:4b") {
       foreach ($p in $prompts) {
           python lab.py $p --vegades 1 --temperature 0 --model $model
       }
   }
   ```

5. Anoteu a la taula la resposta i la velocitat (tokens per segon) de cada model. La velocitat depèn molt de l'ordinador: sense targeta gràfica serà bastant més baixa.

| Prompt | gemma3:1b | gemma3:4b |
| :- | :- | :- |
| Lletres «r» a «strawberry» (la resposta correcta és 3) |Ha respost 1. Incorrecte. | Ha respost 2. Incorrecte.|
| Lletres «r» a «ferrocarril» (la resposta correcta és 4) |Ha respost 2. Incorrecte. |Ha respost 2. Incorrecte. |
| Frase en català (s'entén? té errors?) | Ha generat diverses frases comprensibles, però una resposta massa llarga.|Ha generat una frase clara i correcta en català. |
| 17 × 23 (la resposta correcta és 391) |Correcte, però ha explicat el càlcul en italià. |Correcte, amb una explicació en català. |
| Ha respost en català? |Parcialment. Ha canviat a l'italià en el càlcul. | Sí.|
| Velocitat (tokens per segon) | 63.44 tokens/s| 21.49 tokens/s|

## Preguntes

1. Quines diferències de qualitat observeu entre els dos models?

   **Resposta:**
El model gemma3:4b dona respostes més clares i segueix millor les instruccions. El model gemma3:1b ha respost en italià a la multiplicació i ha donat una resposta massa llarga sobre Barcelona. Tots dos han encertat la multiplicació, però han fallat en comptar les lletres.

2. I de velocitat? Quin és l'equilibri entre mida, qualitat i recursos?

   **Resposta:**
El model petit és més ràpid, amb una velocitat mitjana de 63.44 tokens/s, mentre que el model gran té 21.49 tokens/s. El model petit necessita menys recursos i és més ràpid, però el gran dona respostes de millor qualitat. Per això, cal triar segons la velocitat i la qualitat que necessitem.

3. Per què creieu que comptar lletres és difícil per a un LLM? (Pista: el model veu tokens, no lletres.)

   **Resposta:**
Perquè un LLM treballa amb tokens, no directament amb lletres individuals. Un token pot representar una paraula o una part d'una paraula. Per això, el model pot tenir dificultats per comptar correctament les lletres.