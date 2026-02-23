import flet as ft
import json

users_file = 'users.json'

def load_users():
    try:
        with open(users_file, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

users = load_users()

def main(page):
    page.title = "Interior Design App"

    def login(e):
        username = username_input.value
        password = password_input.value
        if username in users and users[username]['password'] == password:
            page.controls = []
            page.add(ft.Text(f"Welcome, {username}!", style=ft.TextStyle(size=24)))
            main_screen(username)
        else:
            page.add(ft.Text("Invalid username or password!"))

    def main_screen(username):
        def add_project(e):
            project_name = project_input.value
            if project_name:
                users[username]['profile']['projects'].append(project_name)
                with open(users_file, 'w') as f:
                    json.dump(users, f, indent=4)
                page.add(ft.Text(f"Project '{project_name}' added!"))
                project_input.value = ''
                page.update()
                view_projects(e)
            else:
                page.add(ft.Text("Please enter a project name!"))

        def view_profile(e):
            profile = users[username]['profile']
            page.add(
                ft.Column(
                    [
                        ft.Text(f"Business Name: {profile['business_name']}", style=ft.TextStyle(size=18)),
                        ft.Text(f"Location: {profile['location']}", style=ft.TextStyle(size=18)),
                    ]
                )
            )

        def view_projects(e):
            projects_container.controls = []
            projects = users[username]['profile']['projects']
            colors = ["                                                     
            for i, project in enumerate(projects):
                color = colors[i % len(colors)]
                projects_container.controls.append(
                    ft.Card(
                        content=ft.Container(
                            content=ft.Text(project, style=ft.TextStyle(size=18, color="#FF69B4", "#34A85A", "#FFC107", "#8E24AA", "#4CAF50"]
            for i, project in enumerate(projects):
                color = colors[i % len(colors)]
                projects_container.controls.append(
                    ft.Card(
                        content=ft.Container(
                            content=ft.Text(project, style=ft.TextStyle(size=18, color="white")),
                            padding=10,
                            bgcolor=color,
                        )
                    )
                )
            page.update()

        project_input = ft.TextField(hint_text="Enter project name", width=300)
        projects_container = ft.Column()

        page.add(
            ft.Column(
                [
                    ft.Text(f"Welcome, {username}!", style=ft.TextStyle(size=24)),
                    project_input,
                    ft.ElevatedButton("Add Project", on_click=add_project, bgcolor="green", color="white"),
                    ft.ElevatedButton("View Profile", on_click=view_profile),
                    ft.ElevatedButton("View Projects", on_click=view_projects),
                    projects_container,
                ]
            )
        )

    username_input = ft.TextField(hint_text="Enter username", width=300)
    password_input = ft.TextField(hint_text="Enter password", password=True, width=300)

    page.add(
        ft.Column(
            [
                ft.Text("Login", style=ft.TextStyle(size=24)),
                username_input,
                password_input,
                ft.ElevatedButton("Login", on_click=login),
            ]
        )
    )

ft.app(target=main)