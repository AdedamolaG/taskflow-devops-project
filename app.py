
from flask import Flask, request, redirect, render_template_string, abort

app = Flask(__name__)

tasks = [
    {"id": 1, "title": "Learn Python", "completed": False},
    {"id": 2, "title": "Learn Docker", "completed": False},
    {"id": 3, "title": "Build a DevOps project", "completed": False}
]

next_task_id = 4


@app.route("/", methods=["GET", "POST"])
def home():
    global next_task_id

    if request.method == "POST":
        new_task = request.form.get("task", "").strip()

        if new_task:
            tasks.append({
                "id": next_task_id,
                "title": new_task,
                "completed": False
            })
            next_task_id += 1

        return redirect("/")

    total_tasks = len(tasks)
    completed_tasks = sum(task["completed"] for task in tasks)
    pending_tasks = total_tasks - completed_tasks

    html = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>TaskFlow | My Task Manager</title>

        <style>
            * {
                box-sizing: border-box;
                margin: 0;
                padding: 0;
            }

            body {
                font-family: Arial, sans-serif;
                background: #f4f5fb;
                color: #20243a;
                min-height: 100vh;
            }

            .layout {
                display: flex;
                min-height: 100vh;
            }

            .sidebar {
                width: 245px;
                background: #171a35;
                color: white;
                padding: 35px 24px;
            }

            .brand {
                font-size: 25px;
                font-weight: bold;
                margin-bottom: 55px;
            }

            .brand span {
                color: #9b8cff;
            }

            .sidebar-label {
                color: #9296b3;
                font-size: 12px;
                text-transform: uppercase;
                letter-spacing: 1.5px;
                margin-bottom: 18px;
            }

            .nav-item {
                background: #303356;
                padding: 14px;
                border-radius: 10px;
                color: white;
                font-size: 14px;
            }

            .main {
                flex: 1;
                padding: 45px;
                max-width: 1200px;
            }

            .welcome {
                margin-bottom: 30px;
            }

            .welcome h1 {
                font-size: 30px;
                margin-bottom: 9px;
            }

            .welcome p {
                color: #85899e;
                font-size: 15px;
            }

            .stats {
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 18px;
                margin-bottom: 35px;
            }

            .stat-card {
                background: white;
                padding: 24px;
                border-radius: 16px;
                border: 1px solid #ececf4;
            }

            .stat-card p {
                color: #85899e;
                font-size: 13px;
                margin-bottom: 13px;
            }

            .stat-card h2 {
                font-size: 30px;
            }

            .total h2 { color: #6554d9; }
            .completed h2 { color: #16a47b; }
            .pending h2 { color: #ed9944; }

            .content {
                background: white;
                border-radius: 18px;
                padding: 28px;
                border: 1px solid #ececf4;
            }

            .section-heading {
                font-size: 20px;
                margin-bottom: 20px;
            }

            .add-form {
                display: flex;
                gap: 12px;
                margin-bottom: 30px;
            }

            .add-form input {
                flex: 1;
                min-width: 0;
                padding: 15px;
                border: 1px solid #dedfeb;
                border-radius: 10px;
                font-size: 14px;
                outline: none;
            }

            .add-form input:focus {
                border-color: #7665e8;
            }

            button {
                border: none;
                cursor: pointer;
                font-weight: bold;
                transition: 0.2s;
            }

            .add-button {
                background: #6958df;
                color: white;
                padding: 0 22px;
                border-radius: 10px;
            }

            .add-button:hover { background: #5140c5; }

            .task-list { list-style: none; }

            .task-item {
                display: flex;
                justify-content: space-between;
                align-items: center;
                gap: 15px;
                padding: 17px 0;
                border-bottom: 1px solid #f0f0f5;
            }

            .task-item:last-child { border-bottom: none; }

            .task-title {
                font-size: 14px;
                font-weight: 600;
                overflow-wrap: anywhere;
            }

            .task-title.done {
                color: #a1a4b2;
                text-decoration: line-through;
            }

            .task-actions {
                display: flex;
                align-items: center;
                flex-wrap: wrap;
                gap: 8px;
            }

            .status {
                font-size: 11px;
                font-weight: bold;
                padding: 7px 11px;
                border-radius: 20px;
            }

            .status.pending {
                color: #bd7924;
                background: #fff2dc;
            }

            .status.completed {
                color: #13845f;
                background: #ddf7ed;
            }

            .action-button {
                padding: 9px 12px;
                border-radius: 8px;
                font-size: 11px;
                text-decoration: none;
                display: inline-block;
            }

            .complete-button, .edit-button {
                background: #eeeaff;
                color: #6554d9;
            }

            .complete-button:hover, .edit-button:hover {
                background: #ded8ff;
            }

            .delete-button {
                background: #fff0f0;
                color: #d94c4c;
            }

            .delete-button:hover { background: #ffdede; }

            .empty {
                color: #85899e;
                text-align: center;
                padding: 25px 0;
                font-size: 14px;
            }

            .edit-card {
                background: white;
                border-radius: 18px;
                padding: 30px;
                max-width: 650px;
                border: 1px solid #ececf4;
            }

            .edit-card h2 {
                margin-bottom: 10px;
            }

            .edit-card p {
                color: #85899e;
                font-size: 14px;
                margin-bottom: 22px;
            }

            .edit-form input {
                width: 100%;
                padding: 15px;
                border: 1px solid #dedfeb;
                border-radius: 10px;
                font-size: 14px;
                margin-bottom: 15px;
            }

            .save-button {
                background: #6958df;
                color: white;
                padding: 13px 20px;
                border-radius: 10px;
            }

            .cancel-link {
                color: #6554d9;
                text-decoration: none;
                font-size: 14px;
                margin-left: 15px;
            }

            @media (max-width: 750px) {
                .sidebar { display: none; }
                .main { padding: 25px 16px; }
                .stats { gap: 10px; }
                .stat-card { padding: 16px 12px; }
                .stat-card h2 { font-size: 24px; }
                .content { padding: 20px 15px; }
                .task-item {
                    align-items: flex-start;
                    flex-direction: column;
                }
                .add-form { flex-direction: column; }
                .add-button { padding: 14px; }
            }
        </style>
    </head>

    <body>
        <div class="layout">
            <aside class="sidebar">
                <div class="brand">Task<span>Flow.</span></div>
                <p class="sidebar-label">Workspace</p>
                <div class="nav-item">My Tasks</div>
            </aside>

            <main class="main">
                <header class="welcome">
                    <h1>My Dashboard</h1>
                    <p>Stay organised, focused and on top of your goals.</p>
                </header>

                <section class="stats">
                    <div class="stat-card total">
                        <p>Total Tasks</p>
                        <h2>{{ total_tasks }}</h2>
                    </div>

                    <div class="stat-card completed">
                        <p>Completed Tasks</p>
                        <h2>{{ completed_tasks }}</h2>
                    </div>

                    <div class="stat-card pending">
                        <p>Pending Tasks</p>
                        <h2>{{ pending_tasks }}</h2>
                    </div>
                </section>

                <section class="content">
                    <h2 class="section-heading">Add a New Task</h2>

                    <form class="add-form" method="POST">
                        <input
                            type="text"
                            name="task"
                            placeholder="What do you need to get done?"
                            required
                        >
                        <button class="add-button" type="submit">
                            + Add Task
                        </button>
                    </form>

                    <h2 class="section-heading">Your Tasks</h2>

                    <ul class="task-list">
                        {% for task in tasks %}
                            <li class="task-item">
                                <span class="task-title {{ 'done' if task.completed else '' }}">
                                    {{ task.title }}
                                </span>

                                <div class="task-actions">
                                    {% if task.completed %}
                                        <span class="status completed">Completed</span>
                                    {% else %}
                                        <span class="status pending">Pending</span>

                                        <form action="/complete/{{ task.id }}" method="POST">
                                            <button class="action-button complete-button" type="submit">
                                                Mark Complete
                                            </button>
                                        </form>
                                    {% endif %}

                                    <a class="action-button edit-button"
                                       href="/edit/{{ task.id }}">
                                        Edit
                                    </a>

                                    <form action="/delete/{{ task.id }}"
                                          method="POST"
                                          onsubmit="return confirm('Are you sure you want to delete this task?');">
                                        <button class="action-button delete-button" type="submit">
                                            Delete
                                        </button>
                                    </form>
                                </div>
                            </li>
                        {% else %}
                            <li class="empty">
                                No tasks yet. Add your first task above!
                            </li>
                        {% endfor %}
                    </ul>
                </section>
            </main>
        </div>
    </body>
    </html>
    """

    return render_template_string(
        html,
        tasks=tasks,
        total_tasks=total_tasks,
        completed_tasks=completed_tasks,
        pending_tasks=pending_tasks
    )


@app.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            break

    return redirect("/")


@app.route("/edit/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):
    task = next((task for task in tasks if task["id"] == task_id), None)

    if task is None:
        abort(404)

    if request.method == "POST":
        updated_title = request.form.get("title", "").strip()

        if updated_title:
            task["title"] = updated_title

        return redirect("/")

    html = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Edit Task | TaskFlow</title>
        <style>
            * { box-sizing: border-box; }
            body {
                font-family: Arial, sans-serif;
                background: #f4f5fb;
                color: #20243a;
                padding: 50px 20px;
            }
            .edit-card {
                background: white;
                max-width: 550px;
                margin: 50px auto;
                padding: 35px;
                border-radius: 18px;
                border: 1px solid #ececf4;
            }
            h1 { margin-bottom: 12px; }
            p { color: #85899e; margin-bottom: 25px; }
            input {
                width: 100%;
                padding: 15px;
                border: 1px solid #dedfeb;
                border-radius: 10px;
                font-size: 15px;
                margin-bottom: 18px;
            }
            button {
                background: #6958df;
                color: white;
                border: none;
                padding: 13px 20px;
                border-radius: 10px;
                cursor: pointer;
                font-weight: bold;
            }
            a {
                color: #6554d9;
                text-decoration: none;
                margin-left: 15px;
            }
        </style>
    </head>
    <body>
        <div class="edit-card">
            <h1>Edit Task</h1>
            <p>Update your task details below.</p>

            <form method="POST">
                <input
                    type="text"
                    name="title"
                    value="{{ task.title }}"
                    required
                    autofocus
                >
                <button type="submit">Save Changes</button>
                <a href="/">Cancel</a>
            </form>
        </div>
    </body>
    </html>
    """

    return render_template_string(html, task=task)


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    global tasks

    tasks = [task for task in tasks if task["id"] != task_id]

    return redirect("/")


@app.route("/health")
def health():
    return {"status": "healthy"}, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
