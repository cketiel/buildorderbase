# Build orders oficiales de BuildBase

[English](README.md) · **Español** · [한국어](README.ko.md)

[![Check](https://github.com/cketiel/buildorders-db/actions/workflows/check.yml/badge.svg)](https://github.com/cketiel/buildorders-db/actions/workflows/check.yml)
[![Licencia: CC BY 4.0](https://img.shields.io/badge/licencia-CC%20BY%204.0-blue.svg)](LICENSE)

La base de datos oficial de build orders de StarCraft: Brood War y Remastered, hecha para
[BuildBase](https://github.com/cketiel/buildbase). Cada build order es un archivo de texto `.bo`,
organizado por raza y enfrentamiento, con sus counters y una página de ayuda en inglés, español y
coreano.

> [!NOTE]
> Por ahora la base de datos está vacía: la estructura, el formato y las comprobaciones están listos, y
> los primeros build orders y páginas de ayuda están en redacción.

## Contenido

| | |
| --- | --- |
| [`builds/`](builds/) | Build orders, `builds/<raza>/<enfrentamiento>/<id>.bo` |
| [`units.txt`](units.txt) | Counters de unidades: qué unidad vence a cuál |
| [`units-data.txt`](units-data.txt) | Datos de juego de cada unidad: coste, tiempo, tamaño, daño y su tipo |
| [`STATS.md`](STATS.md) | Estadísticas: build orders por enfrentamiento, tipo, dificultad y época, y el avance de la ayuda en cada idioma |
| [`help/`](help/) | La ayuda: glosario, notación, counters de unidades, enfrentamientos y una página por build order, en [inglés](help/en/), [español](help/es/) y [coreano](help/ko/) |
| [`database.txt`](database.txt) | Manifiesto: versión, fecha y número de build orders |
| [`docs/FORMAT.md`](docs/FORMAT.md) | El formato de cada archivo (en inglés) |

Cada build order indica además su dificultad y su época (clásica o moderna), los mapas donde es fuerte o débil, puntos de control (dónde deberías estar en cada momento), qué explorar para reconocer el plan del rival, sus variantes (un árbol de variantes) y partidas profesionales donde se jugó.

## Cómo usarla

**En BuildBase**: **Base de datos → Descargar la base de datos oficial** descarga la última versión y
la comprueba; **Buscar actualizaciones** dice si hay una más nueva. BuildBase no se conecta a internet
si no se lo pides.

**A mano**: descarga `buildorders-db-<versión>.zip` de
[Releases](https://github.com/cketiel/buildorders-db/releases) y abre su carpeta en BuildBase, o clona
el repositorio. Los archivos son texto plano y se leen con cualquier editor.

Los build orders que añades en BuildBase van a tu propia base de datos local, que se muestra junto a la
oficial y marcada como no oficial. Las actualizaciones de la oficial nunca los tocan.

## Versiones

Cada versión lleva el nombre de su fecha (`2026.12.04`), la misma que `version` en `database.txt`. Lo
que cambia en cada una está en el [CHANGELOG](CHANGELOG.md).

## Contribuir

Las sugerencias son bienvenidas: usa el formulario **Suggest a build order** de los issues, o
**Sugerir para la base de datos oficial** en BuildBase, que lo rellena por ti. Los pull requests siguen
[CONTRIBUTING.md](CONTRIBUTING.md). Todos los textos están escritos con nuestras propias palabras, y
cada contribución se publica con licencia CC BY 4.0.

## Licencia

Los build orders, los counters de unidades y la ayuda tienen licencia
[Creative Commons Atribución 4.0](LICENSE): se pueden usar, compartir y adaptar libremente, citando
«BuildBase official build orders». Los scripts son MIT.

StarCraft y Brood War son marcas registradas de Blizzard Entertainment, Inc. Este proyecto no está
afiliado a Blizzard Entertainment.
