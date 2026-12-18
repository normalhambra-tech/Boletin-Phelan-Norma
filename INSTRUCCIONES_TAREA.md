# Instrucciones de la revisión cuatrimestral del boletín

Esta tarea se ejecuta **cada 4 meses** (18 de abril, 18 de agosto y 18 de diciembre) en el PC de Norma. Carpeta del proyecto:
`C:\Users\norma\22q13 org\newsletter-pms`

## 1. Buscar novedades

1. Lee `data/sitios.json`. Contiene `actualizado` (fecha ISO) y `entradas` (lista). Toda URL que ya esté ahí se considera conocida.
2. Busca en internet (WebSearch; WebFetch si hace falta comprobar una página) webs y perfiles de redes sociales sobre el **síndrome de Phelan-McDermid**, **SHANK3** y la **deleción 22q13**, en **todos los idiomas**. Como la revisión es cada 4 meses, cubre en la misma pasada todos los idiomas y redes. Como mínimo:
   - Inglés, español, portugués, francés, italiano, alemán, neerlandés, lenguas nórdicas, polaco, ruso/ucraniano, turco, hebreo, árabe, japonés, chino y coreano (usa el nombre del síndrome en cada idioma y en su propio alfabeto).
   - Redes: Facebook (páginas y grupos), Instagram, TikTok, YouTube, X, LinkedIn, Reddit, Bluesky/Threads, podcasts, blogs de familias.
   - Prioriza lo publicado **desde la revisión anterior** (búsquedas con el año y los meses del periodo, «nuevo», «lanza», «crea», noticias).
   **Excluidos (no añadir nunca):** Chromosome 22 Central / 22q Central (c22c.org y sus redes, como @C22Central) y cualquier página centrada en la deleción **22q11** (síndrome de DiGeorge o velocardiofacial). Son condiciones distintas y no queremos que se confundan con 22q13.
   **Cuidado con la sigla «PMS»:** en muchos idiomas también significa síndrome premenstrual (PMS, PMDD, SPM, TPM, ПМС, 월경전증후군, 月経前症候群, 经前期综合征…), y hay otros «PMS» que no tienen nada que ver. Nunca añadas una página solo porque dice «PMS»: tiene que mencionar Phelan-McDermid, 22q13 o SHANK3, en cualquier idioma o alfabeto. Si la descripción que escribes solo dice «PMS», comprueba antes que la página habla del síndrome de Phelan-McDermid.
3. Añade solo lo que **no esté ya** en `entradas` (compara la URL normalizada: sin `www.`, sin barra final, sin parámetros de seguimiento). **Nunca inventes una URL**: solo URLs vistas en resultados de búsqueda o abiertas.
4. Cada entrada nueva lleva exactamente estas claves:
   ```json
   {"name": "...", "url": "https://...", "type": "web|facebook|instagram|x|youtube|tiktok|linkedin|reddit|blog|podcast|registro|investigacion|otro",
    "language": "código ISO 639-1", "country": "ISO 3166 alfa-2 o INT", "topics": ["PMS","SHANK3","22q13"],
    "description": "una frase corta en español", "created": "AAAA-MM, AAAA o null", "first_seen": "AAAA-MM-DD (hoy)",
    "name_en": "nombre en inglés", "description_en": "la misma frase en inglés"}
   ```
   La web es bilingüe (español/inglés): `name_en` y `description_en` son obligatorios. En `name_en` traduce solo las partes en español y deja los nombres propios en su idioma original.
5. Cada entrada nueva lleva también `"categorias"`: de 1 a 3 claves, la más relevante primero, elegidas solo de esta lista (son los filtros de «Temática» de la web):
   `investigacion`, `articulo-revista` (artículo en revista científica o médica), `ensayo-clinico`, `terapias` (fármacos, terapia génica, empresas), `noticia`, `boletin` (boletines y novedades periódicas), `entrevista-familias` (entrevistas, testimonios o historias de familias), `entrevista-medicos`, `entrevista-investigadores`, `guia-practica` (guías clínicas, protocolos, tarjetas de emergencia, guías para familias), `ficha-informativa` (información general), `asociacion`, `comunidad` (grupos y cuentas en redes), `recaudacion`, `eventos`, `clinica` (consultas, unidades y centros), `podcast-video`.
   Usa las categorías de entrevista solo si el título o la descripción lo indican.
6. Si la entrada es un artículo de una revista científica (no una noticia sobre él, ni un preprint), añade también `"revista"`:
   `{"journal": "nombre de la revista", "issn": "xxxx-xxxx o null", "year": año o null, "sjr": valor SJR o null, "quartile": "Q1".."Q4" o null, "sjr_year": año del SJR o null}`.
   El SJR y el cuartil se toman de SCImago (scimagojr.com) con WebSearch. **Nunca te inventes la cifra**: si no la puedes confirmar, pon `null`. La web ordena las publicaciones por este valor.
   No pongas `"inicial": true` en las entradas nuevas: esa marca es solo para el listado de partida y hace que no salgan resaltadas.
7. **Comprueba los enlaces de las publicaciones nuevas** (solo esas; el resto ya lo ha comprobado la otra tarea). Después de añadirlas, ejecuta `python -I tools/comprobar_enlaces.py --nuevas`. Si alguna sale rota, búscale la dirección correcta o quítala antes de publicar. Si sale en «revisar», ábrela con WebFetch para confirmar que funciona.
8. Pon en `actualizado` la fecha y hora de hoy (`AAAA-MM-DDTHH:MM`), aunque no haya novedades. Guarda el JSON en UTF-8 y comprueba que sigue siendo válido.

## 1 bis. Comprobar que los enlaces siguen funcionando (en cada revisión)

Para mantener la calidad de lo publicado, cada mes de revisión se comprueban todos los enlaces ya publicados, no solo los nuevos. Lo hace una tarea programada aparte, `boletin-phelan-enlaces`, **siempre en bloques de 50 enlaces** y justo antes de cada revisión: los días impares del 1 al 17 de abril, agosto y diciembre (9 bloques, hasta 450 enlaces). Si algún ciclo no se termina a tiempo, se sigue en bloques de 50 después del día 18. La revisión del día 18 **solo comprueba los enlaces de las publicaciones nuevas** que añade (ver más abajo).

1. En la carpeta del proyecto, ejecuta `python -I tools/comprobar_enlaces.py --bloque 50` (siempre 50). El script lleva la cuenta de los enlaces ya revisados ese mes en `data/partes/enlaces-estado.json`. Muestra un resumen y guarda el detalle en `data/partes/enlaces.json`. La carpeta `data/partes` no se publica.
2. Para cada enlace **roto** (404/410, o el dominio ya no existe):
   - Busca con WebSearch si la misma página, cuenta o publicación tiene una dirección nueva (cambio de dominio, nueva URL del artículo, DOI, copia en PubMed Central…).
   - Si la encuentras y es claramente la misma, cambia `url` por la nueva y deja el resto de la entrada igual, incluida `first_seen`. Cambia también la URL en `nuevas` de `data/ediciones.json` si aparece allí.
   - Si no la encuentras, **elimina la entrada** de `sitios.json` y quita su URL de `nuevas` en todas las ediciones.
3. Para cada enlace en **revisar** (403, 429, errores 5xx, tiempo agotado, certificado): muchas webs bloquean a los robots. Compruébalo con WebFetch o con una búsqueda. Solo se trata como roto si confirmas que la página ya no existe. Si solo es un bloqueo, se deja como está.
4. Los enlaces **no_verificables** son redes sociales que bloquean las comprobaciones automáticas. No se tocan, salvo que una búsqueda confirme que la cuenta o la publicación se ha borrado.
5. Nunca inventes una URL de sustitución: solo direcciones vistas en resultados de búsqueda o abiertas.
6. En el resumen final indica cuántos enlaces se han comprobado, cuáles se han sustituido (antiguo → nuevo) y cuáles se han eliminado.

## 2. Edición (una por revisión)

En cada revisión añade una edición a `data/ediciones.json` → `ediciones`:
```json
{"numero": <anterior + 1>, "fecha": "AAAA-MM-DD", "resumen": "3-5 frases en español con lo más destacado del periodo", "resumen_en": "el mismo resumen en inglés", "nuevas": ["urls de lo publicado en los últimos 4 meses"]}
```
Añade también `"periodo"` y `"periodo_en"`, el periodo que cubre la edición (por ejemplo `"diciembre de 2026 – abril de 2027"` y `"December 2026 – April 2027"`). La web muestra la edición actual y la anterior; las más antiguas se consultan con el filtro «Boletín» del buscador, que reúne sus `nuevas` y sus `destacados`.
Añade también `"destacados"`: la lista ordenada de URLs, entre 4 y 8, de los enlaces que el `resumen` cita como lo más destacado. Usa la fuente original cuando exista: la nota de prensa, el artículo científico o el registro del ensayo. Si un medio de divulgación lo cuenta de forma más fácil de entender, puedes añadirlo también. La web los muestra como tarjetas con enlace directo justo debajo del resumen, así que cada cosa que destaque el resumen debe tener aquí su enlace, y nada que el resumen no mencione.
`nuevas` decide qué se marca como «NUEVO» en la web. Incluye solo las entradas cuyo contenido se publicó o se creó en los **últimos cuatro meses**, según su campo `created` o, si no lo tiene, la fecha de la propia página. Lo que se haya encontrado ahora pero sea antiguo se añade al directorio sin marcarlo como nuevo, para no exagerar las novedades.
Si ya existe una edición con la fecha de hoy, actualízala en vez de duplicarla.

## 3. Publicar

En la carpeta del proyecto, ejecuta:
```
git add -A
git commit -m "Actualización AAAA-MM-DD: N novedades"
git push
```
Si `git push` falla (sin conexión, credenciales caducadas…), no reintentes en bucle: explica el error en el resumen final.

## 4. Resumen final

Termina con un resumen breve en español: cuántas novedades, cuáles (nombre + idioma) y si se ha publicado bien.
