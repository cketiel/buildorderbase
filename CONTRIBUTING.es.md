# Cómo colaborar

[English](CONTRIBUTING.md)

Gracias por ayudar. Esta base de datos nunca está terminada: el meta cambia y los replays muestran
tiempos mejores, así que cada corrección cuenta. Hay tres formas de participar:

1. **Desde Build Order Studio, sin saber GitHub.** Edita el build order en Build Order Studio y usa **Proponer a la base
   oficial** (en camino: ver
   [MAINTENANCE.md](https://github.com/cketiel/buildorderstudio/blob/main/docs/MAINTENANCE.md) de la app).
   Mientras tanto, usa los formularios de issue **Suggest a build order** o **Report a correction**.
2. **Con un pull request**, si sabes GitHub. El resto de esta guía es para ti.
3. **Como revisor**: los mantenedores invitan a los colaboradores habituales a revisar las propuestas de
   otros.

## Roles

| Rol | Puede | Cómo se obtiene |
| --- | --- | --- |
| Colaborador | Proponer cambios (pull requests, issues). Aparece en los créditos de los build orders que mejora. | Cualquiera |
| Revisor | Revisar y etiquetar propuestas; su aprobación cuenta como consejo | Invitación de un mantenedor |
| Mantenedor | Fusionar en `main` y publicar versiones | El propietario |

Todo cambio llega a `main` con un pull request aprobado por un mantenedor.

## Tu primer pull request

### Lo que necesitas

- Una cuenta de GitHub y [git](https://git-scm.com/).
- [Python 3](https://www.python.org/) para las comprobaciones (sin paquetes).
- [Build Order Studio](https://github.com/cketiel/buildorderstudio), para editar y recalcular tiempos.

### Pasos

1. **Haz un fork** del repositorio en GitHub y clónalo, en una rama con el nombre de tu cambio:

   ```text
   git clone https://github.com/<tú>/buildorderbase
   cd buildorderbase
   git checkout -b fix-pvz-gateway-fe
   ```

2. **Edita.** Abre el `.bo` en Build Order Studio (o en cualquier editor de texto) y corrige lo que esté mal. Si
   cambias los pasos de un build order con `timing = estimated`, recalcula sus tiempos:

   ```text
   buildorderstudio --retime builds/protoss/pvz/pvz-gateway-fe.bo
   ```

3. **Ponte en los créditos.** Añade una línea `contributor` debajo de las que haya, con el nombre con
   el que quieres aparecer, lo que hiciste y la fecha de hoy:

   ```text
   contributor = TuNombre | timings of variation 2 from 12 replays | 2026-12-05
   ```

   En tu primer aporte, añádete a `CONTRIBUTORS.txt`:
   `tu-login | TuNombre | contributor | 2026-12-05 | github`.

4. **Ayuda.** Si el cambio altera lo que dice la página de ayuda, actualiza `help/en/builds/<id>.md` y,
   si puedes, los demás idiomas. Si no, di en el pull request qué idiomas deben seguirlo.
5. **Comprueba.** `check.py` debe terminar con `0 errors`; la integración continua lo vuelve a pasar.

   ```text
   python scripts/stats.py
   python scripts/check.py
   ```

6. **Haz commit, push y abre un pull request** contra `main` desde GitHub:

   ```text
   git add -A
   git commit -m "Fix the gateway timings of PvZ Gateway FE"
   git push -u origin fix-pvz-gateway-fe
   ```

   En la descripción explica **por qué**: los replays que miraste (enlaces o nombres), las partidas, lo
   que viste. La evidencia es lo que hace que un cambio se acepte. Los commits van en inglés.

### Después de enviarlo

Un bot lo etiqueta y comenta un resumen de lo que cambia. Un mantenedor lo revisa, puede pedirte cambios (sube más commits a la misma rama) y lo fusiona. Llega a
los usuarios de Build Order Studio en la siguiente versión. Antes de tu próximo cambio, pon tu fork al día:

```text
git remote add upstream https://github.com/cketiel/buildorderbase
git fetch upstream
git checkout main
git merge upstream/main
```

## Qué cambiar, y cómo

- **Un build order nuevo**: un archivo en `builds/<raza>/<enfrentamiento>/<id>.bo`, con las claves de
  [docs/FORMAT.md](docs/FORMAT.md), su página de ayuda `help/en/builds/<id>.md` y `build-orders` de
  `database.txt` aumentado en uno.
- **Una respuesta nueva al rival** va en una variante, no en una nota. Una subvariante (`1.1`) sale de
  una variante.
- **Nunca cambies un id**: los estudios de los usuarios de Build Order Studio lo usan. Si el nombre está mal,
  cambia `title` y añade el nombre antiguo como `alias`.
- **Los contrarrestos** se escriben solo en el build order que gana (`counters`, `counters-soft`).

## Reglas

- **Un build order por archivo**, en `builds/<raza>/<enfrentamiento>/<id>.bo`.
- **Solo palabras propias.** Las notas y la ayuda se escriben para esta base de datos. No copies texto
  de wikis, foros, guías ni vídeos, ni siquiera traducido. Los hechos (los pasos, los tiempos, qué gana
  a qué) pueden venir de cualquier sitio; la redacción tiene que ser nuestra.
- **`source = BuildOrderBase`** en todos los build orders.
- **Pasos comprobados.** Los pasos tienen que ser posibles en el juego: Build Order Studio rechaza un build order
  que rompe el árbol tecnológico, y la integración continua pasa `python scripts/check.py .`.
- **Estadísticas.** Pasa `python scripts/stats.py` después de añadir o quitar un build order o una
  página de ayuda.
- **Todos los idiomas siguen al inglés.** Un cambio en una página de ayuda en inglés se señala en el
  pull request para que el español y el coreano lo sigan.
- **Sin secciones `[help]`** en los `.bo` de aquí: la ayuda vive en `help/`.
- **Licencia.** Al colaborar aceptas que tu aporte se publica con CC BY 4.0 ([LICENSE](LICENSE)).

## Versiones

Los mantenedores publican una versión cuando hay algo nuevo: ponen la fecha en `version` y `updated` de
`database.txt`, pasan la sección Unreleased del changelog a esa fecha y suben una etiqueta
`vYYYY.MM.DD`. La integración continua comprueba la base de datos y genera el zip que descarga
Build Order Studio.
