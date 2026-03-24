# super_time

A Django time-tracking web app.

## Project Structure

- `config/` — project settings, root URLs, wsgi/asgi
- `base/` — main app (models, views, templates, static files)
- `base/templates/` — all HTML templates
- `base/static/css/styles.css` — global stylesheet

## Key Conventions

- Double blank lines between functions/methods in Python files
- Email is used as the username — `User.username` is always set to the user's email
- Models use singular names (`Sheet`, `Project`)
- Templates extend `base.html` using `{% block title %}` and `{% block content %}`
- Reusable partials (e.g. `navbar.html`) are included with `{% include %}`

## Models

- `Project` — `id`, `name`
- `Sheet` — `id`, `date`, `project` (FK to Project), `activity`, `start` (TimeField), `end` (TimeField)

## URLs

| Name             | Path               | View                    |
|------------------|--------------------|-------------------------|
| `home`           | `/`                | `views.home`            |
| `login`          | `/login/`          | `views.login`           |
| `create_account` | `/create-account/` | `views.create_account`  |

## Layout

- Fixed left navbar (`250px` wide, `position: fixed`)
- `.page-container` uses `flex: 1` and `margin-left: 272px` to sit beside the navbar
- `.main-content` on `<body>` is a flex row
