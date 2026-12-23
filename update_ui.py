import os

if not os.path.exists("manage.py"):
    raise SystemExit("ERROR: Ye script project folder (jahan manage.py hai) ke andar chalayein.")

templates = {}

# ===================== BASE.HTML =====================
templates["templates/base.html"] = r"""<!DOCTYPE html>
<html lang="en" data-bs-theme="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}CampusFix | IT Helpdesk{% endblock %}</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.1/font/bootstrap-icons.css">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg: #0b1120;
            --surface: rgba(17, 24, 39, 0.75);
            --input-bg: #0f172a;
            --border: rgba(148, 163, 184, 0.14);
            --text: #e5e7eb;
            --muted: #94a3b8;
            --accent: #6366f1;
            --accent-2: #06b6d4;
            --grad: linear-gradient(135deg, #6366f1 0%, #8b5cf6 50%, #06b6d4 100%);
        }

        body {
            font-family: 'Poppins', sans-serif;
            color: var(--text);
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            background:
                radial-gradient(circle at 10% 0%, rgba(99, 102, 241, 0.18), transparent 40%),
                radial-gradient(circle at 90% 100%, rgba(6, 182, 212, 0.14), transparent 40%),
                var(--bg);
            background-attachment: fixed;
        }

        .grad-text {
            background: var(--grad);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }

        /* ---------- Navbar ---------- */
        .cf-nav {
            background: rgba(11, 17, 32, 0.8);
            backdrop-filter: blur(14px);
            border-bottom: 1px solid var(--border);
        }
        .cf-brand { font-weight: 700; font-size: 1.4rem; display: flex; align-items: center; gap: .6rem; }
        .brand-icon {
            width: 38px; height: 38px; border-radius: 11px;
            display: inline-flex; align-items: center; justify-content: center;
            background: var(--grad); color: #fff; font-size: 1.05rem;
            transition: transform .5s ease;
        }
        .cf-brand:hover .brand-icon { transform: rotate(-20deg) scale(1.1); }
        .cf-link { color: var(--muted) !important; font-weight: 500; transition: color .2s; }
        .cf-link:hover { color: #fff !important; }

        .user-pill {
            display: inline-flex; align-items: center; gap: .5rem;
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid var(--border);
            border-radius: 999px; padding: .3rem .9rem .3rem .3rem;
            font-weight: 500;
        }
        .avatar {
            width: 28px; height: 28px; border-radius: 50%;
            background: var(--grad); color: #fff; font-size: .8rem; font-weight: 700;
            display: inline-flex; align-items: center; justify-content: center;
        }

        /* ---------- Buttons ---------- */
        .btn-glow, .btn-edit {
            position: relative; overflow: hidden; border: none;
            border-radius: 12px; font-weight: 600;
            transition: transform .25s ease, box-shadow .25s ease, background-position .5s ease;
        }
        .btn-glow {
            background: var(--grad); background-size: 200% 200%; color: #fff;
        }
        .btn-glow:hover {
            color: #fff; transform: translateY(-2px);
            background-position: 100% 0;
            box-shadow: 0 10px 25px -5px rgba(99, 102, 241, 0.65);
        }
        .btn-edit {
            background: linear-gradient(135deg, #f59e0b, #f97316); color: #111827;
        }
        .btn-edit:hover {
            color: #111827; transform: translateY(-2px);
            box-shadow: 0 10px 25px -5px rgba(249, 115, 22, 0.6);
        }
        .btn-glow::after, .btn-edit::after {
            content: ""; position: absolute; top: 0; left: -75%;
            width: 50%; height: 100%;
            background: linear-gradient(120deg, transparent, rgba(255, 255, 255, 0.4), transparent);
            transform: skewX(-20deg); transition: left .6s ease;
        }
        .btn-glow:hover::after, .btn-edit:hover::after { left: 130%; }
        .btn-glow:active, .btn-edit:active, .btn-ghost:active { transform: scale(.96); }

        .btn-ghost {
            background: transparent; color: var(--text);
            border: 1px solid var(--border); border-radius: 12px; font-weight: 500;
            transition: all .25s ease;
        }
        .btn-ghost:hover {
            color: #fff; border-color: var(--accent);
            background: rgba(99, 102, 241, 0.12); transform: translateY(-2px);
        }

        /* ---------- Cards ---------- */
        .cf-card {
            background: var(--surface);
            border: 1px solid var(--border);
            border-radius: 18px;
            backdrop-filter: blur(10px);
            box-shadow: 0 10px 30px -15px rgba(0, 0, 0, 0.6);
        }
        .ticket-card { transition: transform .3s ease, border-color .3s ease, box-shadow .3s ease; }
        .ticket-card:hover {
            transform: translateY(-4px);
            border-color: rgba(99, 102, 241, 0.55);
            box-shadow: 0 18px 40px -12px rgba(99, 102, 241, 0.35);
        }
        .ticket-card.mine { border-left: 4px solid var(--accent-2); }

        .ticket-title {
            color: #f1f5f9; font-weight: 600; font-size: 1.1rem;
            text-decoration: none; transition: color .2s;
        }
        .ticket-title:hover { color: #a5b4fc; }

        .meta { display: flex; flex-wrap: wrap; align-items: center; gap: 1rem; color: var(--muted); font-size: .85rem; }

        /* ---------- Badges ---------- */
        .chip { display: inline-flex; align-items: center; padding: .25rem .7rem; border-radius: 999px; font-size: .75rem; font-weight: 600; }
        .chip-cat { background: rgba(99, 102, 241, 0.15); color: #a5b4fc; }
        .chip-mine { background: rgba(6, 182, 212, 0.15); color: #67e8f9; vertical-align: middle; }

        .prio { padding: .4rem .9rem; border-radius: 999px; font-size: .75rem; font-weight: 600; white-space: nowrap; }
        .prio-high { background: rgba(239, 68, 68, 0.15); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.45); animation: pulse 2s infinite; }
        .prio-medium { background: rgba(245, 158, 11, 0.15); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.45); }
        .prio-low { background: rgba(16, 185, 129, 0.15); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.45); }

        /* ---------- Detail page ---------- */
        .info-box { background: rgba(15, 23, 42, 0.7); border: 1px solid var(--border); border-radius: 14px; padding: 1rem; height: 100%; }
        .info-box .label { color: var(--muted); font-size: .8rem; margin-bottom: .25rem; }
        .info-box .value { font-weight: 600; }
        .section-label { color: var(--muted); text-transform: uppercase; letter-spacing: 1px; font-size: .8rem; }
        .desc-box { background: rgba(15, 23, 42, 0.7); border: 1px solid var(--border); border-radius: 14px; padding: 1.25rem; line-height: 1.8; }
        .desc-box p:last-child { margin-bottom: 0; }
        .border-top-soft { border-top: 1px solid var(--border); }

        /* ---------- Forms ---------- */
        .form-label { font-weight: 500; color: #cbd5e1; }
        .form-control, .form-select {
            background-color: var(--input-bg); color: var(--text);
            border: 1px solid var(--border); border-radius: 12px; padding: .7rem 1rem;
            transition: border-color .2s, box-shadow .2s;
        }
        .form-control:focus, .form-select:focus {
            background-color: var(--input-bg); color: var(--text);
            border-color: var(--accent); box-shadow: 0 0 0 .25rem rgba(99, 102, 241, 0.25);
        }
        .form-control::placeholder { color: #64748b; }
        .field-error { color: #f87171; font-size: .85rem; margin-top: .4rem; animation: shake .4s ease; }
        .cf-alert { background: rgba(239, 68, 68, 0.12); border: 1px solid rgba(239, 68, 68, 0.4); color: #fca5a5; border-radius: 12px; }

        .icon-circle {
            width: 64px; height: 64px; border-radius: 50%;
            display: flex; align-items: center; justify-content: center;
            background: var(--grad); color: #fff; font-size: 1.6rem;
            box-shadow: 0 10px 30px -8px rgba(99, 102, 241, 0.7);
            animation: float 3s ease-in-out infinite;
        }
        .icon-circle.danger { background: linear-gradient(135deg, #ef4444, #f97316); box-shadow: 0 10px 30px -8px rgba(239, 68, 68, 0.7); }

        .empty-icon { font-size: 3.5rem; color: #818cf8; animation: float 3s ease-in-out infinite; }

        .cf-footer { color: var(--muted); border-top: 1px solid var(--border); }

        /* ---------- Animations ---------- */
        .fade-up { animation: fadeUp .55s ease both; }
        @keyframes fadeUp { from { opacity: 0; transform: translateY(20px); } to { opacity: 1; transform: translateY(0); } }
        @keyframes pulse { 0%, 100% { box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.45); } 50% { box-shadow: 0 0 0 6px rgba(239, 68, 68, 0); } }
        @keyframes float { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-8px); } }
        @keyframes shake { 0%, 100% { transform: translateX(0); } 25% { transform: translateX(-4px); } 75% { transform: translateX(4px); } }
    </style>
</head>
<body>
    <nav class="navbar navbar-expand-lg cf-nav sticky-top">
        <div class="container">
            <a class="navbar-brand cf-brand" href="{% url 'ticket_list' %}">
                <span class="brand-icon"><i class="bi bi-tools"></i></span>
                <span class="grad-text">CampusFix</span>
            </a>
            <button class="navbar-toggler border-0" type="button" data-bs-toggle="collapse" data-bs-target="#mainNav"
                    aria-controls="mainNav" aria-expanded="false" aria-label="Toggle navigation">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="mainNav">
                <ul class="navbar-nav me-auto ms-lg-3">
                    <li class="nav-item">
                        <a class="nav-link cf-link" href="{% url 'ticket_list' %}"><i class="bi bi-grid me-1"></i>All Tickets</a>
                    </li>
                </ul>
                <div class="d-flex flex-column flex-lg-row align-items-lg-center gap-2 gap-lg-3 py-3 py-lg-0">
                    {% if user.is_authenticated %}
                        <a class="btn btn-glow btn-sm px-3" href="{% url 'ticket_create' %}">+ New Ticket</a>
                        <span class="user-pill">
                            <span class="avatar">{{ user.username|first|upper }}</span>{{ user.username }}
                        </span>
                        <form method="post" action="{% url 'logout' %}" class="m-0">
                            {% csrf_token %}
                            <button type="submit" class="btn btn-ghost btn-sm px-3 w-100">
                                <i class="bi bi-box-arrow-right me-1"></i>Log out
                            </button>
                        </form>
                    {% else %}
                        <a class="btn btn-glow btn-sm px-3" href="{% url 'login' %}">
                            <i class="bi bi-box-arrow-in-right me-1"></i>Log in
                        </a>
                    {% endif %}
                </div>
            </div>
        </div>
    </nav>

    <main class="container py-4 py-lg-5 flex-grow-1">
        {% block content %}{% endblock %}
    </main>

    <footer class="cf-footer text-center py-4">
        <small>&copy; 2026 CampusFix &middot; University IT Helpdesk</small>
    </footer>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
"""

# ===================== TICKET LIST =====================
templates["templates/tickets/ticket_list.html"] = r"""{% extends 'base.html' %}

{% block title %}All Tickets | CampusFix{% endblock %}

{% block content %}
<div class="d-flex flex-wrap justify-content-between align-items-center gap-3 mb-4 fade-up">
    <div>
        <h1 class="h2 fw-bold mb-1">Helpdesk <span class="grad-text">Tickets</span></h1>
        <p class="text-secondary mb-0">{{ tickets|length }} ticket{{ tickets|length|pluralize }} reported &middot; newest first</p>
    </div>
    <a href="{% url 'ticket_create' %}" class="btn btn-glow px-4">+ New Ticket</a>
</div>

{% if tickets %}
    <div class="d-flex flex-column gap-3">
        {% for ticket in tickets %}
            <div class="fade-up" style="animation-delay: calc({{ forloop.counter0 }} * 80ms);">
                <div class="cf-card ticket-card p-3 p-md-4 {% if ticket.reporter_id == user.id %}mine{% endif %}">
                    <div class="d-flex flex-column flex-md-row justify-content-between align-items-md-center gap-3">
                        <div>
                            <a href="{% url 'ticket_detail' ticket.pk %}" class="ticket-title">{{ ticket.title }}</a>
                            {% if ticket.reporter_id == user.id %}
                                <span class="chip chip-mine ms-2"><i class="bi bi-person-check me-1"></i>My Ticket</span>
                            {% endif %}
                            <div class="meta mt-2">
                                <span class="chip chip-cat"><i class="bi bi-tag me-1"></i>{{ ticket.category.name }}</span>
                                <span><i class="bi bi-person me-1"></i>{{ ticket.reporter.username }}</span>
                                <span><i class="bi bi-calendar3 me-1"></i>{{ ticket.created_at|date:"d M Y" }}</span>
                            </div>
                        </div>
                        <div class="d-flex align-items-center gap-2">
                            <span class="prio prio-{{ ticket.priority|lower }}">{{ ticket.priority }}</span>
                            <a href="{% url 'ticket_detail' ticket.pk %}" class="btn btn-ghost btn-sm px-3">View</a>
                            {% if ticket.reporter_id == user.id %}
                                <a href="{% url 'ticket_edit' ticket.pk %}" class="btn btn-edit btn-sm px-3">
                                    <i class="bi bi-pencil-square me-1"></i>Edit
                                </a>
                            {% endif %}
                        </div>
                    </div>
                </div>
            </div>
        {% endfor %}
    </div>
{% else %}
    <div class="cf-card text-center p-5 fade-up">
        <div class="empty-icon mb-2"><i class="bi bi-inbox"></i></div>
        <p class="fs-5 mb-3">No tickets yet.</p>
        <a href="{% url 'ticket_create' %}" class="btn btn-glow px-4">+ New Ticket</a>
    </div>
{% endif %}
{% endblock %}
"""

# ===================== TICKET DETAIL =====================
templates["templates/tickets/ticket_detail.html"] = r"""{% extends 'base.html' %}

{% block title %}{{ ticket.title }} | CampusFix{% endblock %}

{% block content %}
<div class="row justify-content-center">
    <div class="col-lg-8 fade-up">
        <div class="cf-card p-4 p-md-5">
            <div class="d-flex flex-wrap justify-content-between align-items-start gap-3 mb-4">
                <div>
                    <span class="text-secondary small">Ticket #{{ ticket.pk }}</span>
                    <h1 class="h3 fw-bold mt-1 mb-0">{{ ticket.title }}</h1>
                </div>
                <span class="prio prio-{{ ticket.priority|lower }}">{{ ticket.priority }} Priority</span>
            </div>

            <div class="row g-3 mb-4">
                <div class="col-sm-4">
                    <div class="info-box">
                        <div class="label"><i class="bi bi-tag me-1"></i>Category</div>
                        <div class="value">{{ ticket.category.name }}</div>
                    </div>
                </div>
                <div class="col-sm-4">
                    <div class="info-box">
                        <div class="label"><i class="bi bi-person me-1"></i>Reported by</div>
                        <div class="value">{{ ticket.reporter.username }}</div>
                    </div>
                </div>
                <div class="col-sm-4">
                    <div class="info-box">
                        <div class="label"><i class="bi bi-calendar3 me-1"></i>Created</div>
                        <div class="value">{{ ticket.created_at|date:"d M Y, h:i A" }}</div>
                    </div>
                </div>
            </div>

            <h6 class="section-label mb-2">Description</h6>
            <div class="desc-box mb-4">{{ ticket.description|linebreaks }}</div>

            <div class="d-flex flex-wrap justify-content-between gap-2 pt-4 border-top-soft">
                <a href="{% url 'ticket_list' %}" class="btn btn-ghost px-4">
                    <i class="bi bi-arrow-left me-1"></i>Back to List
                </a>
                {% if ticket.reporter_id == user.id %}
                    <a href="{% url 'ticket_edit' ticket.pk %}" class="btn btn-edit px-4">
                        <i class="bi bi-pencil-square me-1"></i>Edit Ticket
                    </a>
                {% endif %}
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""

# ===================== TICKET FORM (Create + Edit) =====================
templates["templates/tickets/ticket_form.html"] = r"""{% extends 'base.html' %}

{% block title %}{% if form.instance.pk %}Edit Ticket{% else %}New Ticket{% endif %} | CampusFix{% endblock %}

{% block content %}
<div class="row justify-content-center">
    <div class="col-md-9 col-lg-7 fade-up">
        <div class="cf-card p-4 p-md-5">
            <div class="text-center mb-4">
                <div class="icon-circle mx-auto mb-3">
                    <i class="bi {% if form.instance.pk %}bi-pencil-square{% else %}bi-plus-lg{% endif %}"></i>
                </div>
                <h1 class="h3 fw-bold mb-1">
                    {% if form.instance.pk %}Edit <span class="grad-text">Ticket</span>{% else %}Report a <span class="grad-text">Problem</span>{% endif %}
                </h1>
                <p class="text-secondary mb-0">Describe the issue so the IT team can fix it quickly.</p>
            </div>

            <form method="post" novalidate>
                {% csrf_token %}

                {% if form.non_field_errors %}
                    <div class="alert cf-alert">{{ form.non_field_errors|join:" " }}</div>
                {% endif %}

                {% for field in form %}
                    <div class="mb-3">
                        <label for="{{ field.id_for_label }}" class="form-label">{{ field.label }}</label>
                        {{ field }}
                        {% for error in field.errors %}
                            <div class="field-error"><i class="bi bi-exclamation-circle me-1"></i>{{ error }}</div>
                        {% endfor %}
                    </div>
                {% endfor %}

                <div class="d-flex justify-content-between gap-2 mt-4">
                    <a href="{% if form.instance.pk %}{% url 'ticket_detail' form.instance.pk %}{% else %}{% url 'ticket_list' %}{% endif %}"
                       class="btn btn-ghost px-4">Cancel</a>
                    <button type="submit" class="btn btn-glow px-5">
                        <i class="bi bi-check2-circle me-1"></i>Save
                    </button>
                </div>
            </form>
        </div>
    </div>
</div>
{% endblock %}
"""

# ===================== LOGIN =====================
templates["templates/registration/login.html"] = r"""{% extends 'base.html' %}

{% block title %}Log In | CampusFix{% endblock %}

{% block content %}
<div class="row justify-content-center mt-lg-4">
    <div class="col-md-7 col-lg-5 fade-up">
        <div class="cf-card p-4 p-md-5">
            <div class="text-center mb-4">
                <div class="icon-circle mx-auto mb-3"><i class="bi bi-shield-lock"></i></div>
                <h1 class="h3 fw-bold mb-1">Welcome to <span class="grad-text">CampusFix</span></h1>
                <p class="text-secondary mb-0">Sign in to report and track IT tickets</p>
            </div>

            {% if form.errors %}
                <div class="alert cf-alert small">
                    <i class="bi bi-exclamation-triangle me-1"></i>Invalid username or password. Please try again.
                </div>
            {% endif %}

            <form method="post" action="{% url 'login' %}">
                {% csrf_token %}
                <input type="hidden" name="next" value="{{ next }}">
                <div class="mb-3">
                    <label for="id_username" class="form-label">Username</label>
                    <input type="text" name="username" id="id_username" class="form-control" placeholder="Enter username" required autofocus>
                </div>
                <div class="mb-4">
                    <label for="id_password" class="form-label">Password</label>
                    <input type="password" name="password" id="id_password" class="form-control" placeholder="Enter password" required>
                </div>
                <button type="submit" class="btn btn-glow w-100 py-2">
                    <i class="bi bi-box-arrow-in-right me-1"></i>Log in
                </button>
            </form>
        </div>
    </div>
</div>
{% endblock %}
"""

# ===================== 403 PAGE =====================
templates["templates/403.html"] = r"""{% extends 'base.html' %}

{% block title %}Access Denied | CampusFix{% endblock %}

{% block content %}
<div class="row justify-content-center mt-lg-4">
    <div class="col-md-7 col-lg-5 fade-up">
        <div class="cf-card text-center p-5">
            <div class="icon-circle danger mx-auto mb-3"><i class="bi bi-shield-x"></i></div>
            <h1 class="h2 fw-bold mb-2">403 &middot; Access Denied</h1>
            <p class="text-secondary mb-4">Only the ticket's reporter is allowed to edit this ticket.</p>
            <a href="{% url 'ticket_list' %}" class="btn btn-glow px-4">
                <i class="bi bi-arrow-left me-1"></i>Back to Tickets
            </a>
        </div>
    </div>
</div>
{% endblock %}
"""

for path, content in templates.items():
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated:", path)

print("\nSUCCESS: Dark interface ready! Browser mein Ctrl + F5 dabayein.")