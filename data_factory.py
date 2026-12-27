from dataclasses import dataclass, field
from uuid import uuid4

import allure
import requests

from config import API_URL


@dataclass
class ProjectData:
    """Данные отдельного проекта, созданного для одного теста."""

    headers: dict[str, str] = field(repr=False)
    title: str = field(
        default_factory=lambda: f"qa-diploma-{uuid4().hex[:12]}"
    )
    project_id: str = ""
    main_board: str = "Сайт для зоомагазина"
    other_board: str = "Фрилансер"
    first_column: str = "Входящие задачи"
    first_task: str = "Авторизация пользователя по номеру телефона"
    second_task: str = "Фильтры по каталогу"

    def create(self, resource: str, body: dict[str, object]) -> str:
        """Создать объект и вернуть его ID."""
        with allure.step(f"Создать тестовый объект: {resource}"):
            response = requests.post(
                f"{API_URL}/{resource}",
                headers=self.headers, json=body, timeout=20,
            )
            assert response.status_code == 201, (
                f"Создание {resource}: HTTP {response.status_code}"
            )
            object_id = response.json()["id"]
            assert isinstance(object_id, str) and object_id
            return object_id

    def prepare(self, user_id: str) -> None:
        """Создать проект и предоставить тестовому пользователю доступ."""
        self.project_id = self.create(
            "projects", {"title": self.title, "users": {user_id: "admin"}}
        )

    def board(self, title: str) -> str:
        """Создать доску в собственном тестовом проекте."""
        return self.create(
            "boards", {"title": title, "projectId": self.project_id}
        )

    def column(self, board_id: str, title: str) -> str:
        """Создать колонку на указанной доске."""
        return self.create(
            "columns", {"title": title, "boardId": board_id}
        )

    def task(self, column_id: str, title: str) -> str:
        """Создать задачу в указанной колонке."""
        return self.create(
            "tasks", {"title": title, "columnId": column_id}
        )

    def cleanup(self) -> None:
        """Удалить временный проект со всеми вложенными объектами."""
        if not self.project_id:
            return
        with allure.step("Удалить временный проект и вложенные объекты"):
            url = f"{API_URL}/projects/{self.project_id}"
            response = requests.put(
                url, headers=self.headers,
                json={"deleted": True}, timeout=20,
            )
            assert response.status_code == 200, (
                f"Удаление проекта: HTTP {response.status_code}"
            )
            result = requests.get(url, headers=self.headers, timeout=20)
            assert result.status_code == 200
            assert result.json()["deleted"] is True
