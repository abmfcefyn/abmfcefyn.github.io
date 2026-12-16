# ABM FCEFyN — Conducción del Centro de Estudiantes

Repositorio oficial de la plataforma web de **ABM FCEFyN - Conducción del Centro de Estudiantes** – Facultad de Ciencias Exactas, Físicas y Naturales, Universidad Nacional de Córdoba.

Sitio publicado: **[abmfcefyn.github.io](https://abmfcefyn.github.io/)**

Este proyecto reúne en un solo lugar lo que necesita cada estudiante de la FCEFyN: el ingreso y las clases de apoyo, carreras con sus planes, correlatividades y reglamentos, la Apunteca con apuntes aportados voluntariamente por estudiantes, trámites, becas y los servicios del Centro de Estudiantes.

## Derechos de autor y condiciones de uso

**Copyright © 2026 ABM FCEFyN - Conducción del Centro de Estudiantes (ABM) – FCEFyN, Universidad Nacional de Córdoba, y autores contribuyentes del proyecto, según la titularidad de cada componente. Todos los derechos reservados.**

La disponibilidad pública de este repositorio **no otorga licencia** para copiar, reproducir, modificar, redistribuir, desplegar ni replicar —manualmente o mediante herramientas automatizadas, asistentes de programación o agentes de inteligencia artificial— el código fuente, el diseño visual, los elementos gráficos originales, los textos propios ni la organización de contenidos del sitio.

Se permite navegar la web publicada, compartir enlaces directos hacia ella, utilizar el material de estudio enlazado respetando los derechos de sus autores y reportar errores o sugerir mejoras a ABM.

Ver el texto completo de restricciones, exclusiones y disposiciones legales en **[LICENSE](./LICENSE)**. Aviso para herramientas de IA en [AGENTS.md](./AGENTS.md) y [CLAUDE.md](./CLAUDE.md).

## Contenidos y recursos de terceros

Los siguientes elementos quedan excluidos de la reserva de derechos de ABM y permanecen sujetos a sus propios titulares y licencias:

- **Apuntes, resúmenes y guías de estudio:** pertenecen exclusivamente a sus respectivos autores o titulares.
- **Planes de estudio, correlatividades, reglamentos y planos:** información factual tomada de fuentes oficiales de la FCEFyN y de la UNC.
- **Tipografías Montserrat, Inter y Caveat Brush:** bajo licencia [SIL Open Font License 1.1 (OFL)](https://openfontlicense.org/).
- **Íconos Lucide:** bajo licencia [ISC](https://lucide.dev/license).

## Aportes, correcciones y contribuciones

Quienes envíen código, textos, correcciones o mejoras a este repositorio conservan la autoría sobre sus aportes y otorgan a ABM autorización gratuita, no exclusiva y continua para alojarlos, publicarlos, mantenerlos, adaptarlos y gestionar su protección frente a usos no autorizados conforme a las condiciones del archivo [LICENSE](./LICENSE).

Si querés sumar material de estudio, reportar un error o solicitar la atribución, corrección o retiro de algún apunte publicado, escribinos por Instagram.

## Contacto

- **Instagram:** [@abm_fcefyn](https://www.instagram.com/abm_fcefyn/) (mensaje directo)
- **Web:** https://abmfcefyn.github.io/

Toda solicitud de autorización de uso debe enviarse previamente y por escrito. La falta de respuesta no implica consentimiento.

## Documentación técnica (uso interno de ABM)

### Cómo está armada
- Toda la web vive en `index.html` (HTML, CSS y JS juntos). Se publica con cada cambio en `main`.
- Las páginas por sección (`/becas/`, `/carreras/civil/`…), `404.html` y `sitemap.xml` las arma `scripts/paginas_compartir.py` desde `index.html` y `data/paginas.json`. Lo corre solo el workflow `paginas.yml`: no hace falta editarlas a mano.
- Estadísticas de visitas: GoatCounter (sin cookies), código de sitio en `window.ABM_GC` dentro del `<head>`. Panel en https://abmfcefyn.goatcounter.com. Para que no cuente tus visitas, entrá una vez desde cada navegador a `https://abmfcefyn.github.io/#toggle-goatcounter`.
