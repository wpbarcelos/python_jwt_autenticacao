import sqlite3
from sqlite3 import Connection
from typing import Tuple


class UserRepository:
    def __init__(self, connection: Connection):
        self.__connection = connection

    def register_user(self, username: str, password: str) -> None:
        cursor = self.__connection.cursor()
        cursor.execute(
            '''
            INSERT INTO users
                (username, password, balance)
            VALUES (?, ?, ?)
            ''',
            (username, password, 0)
        )
        self.__connection.commit()

    def edit_balance(self, user_id: int, new_balance: float) -> None:
        cursor = self.__connection.cursor()
        cursor.execute(
            '''
            UPDATE users
            SET balance = ?
            WHERE id = ?
            ''',
            (new_balance, user_id)
        )
        self.__connection.commit()

    def get_user_by_username(self, username: str):
        cursor = self.__connection.cursor()
        cursor.execute(
            '''
            select id, username, password
            from users
            where username = ?
            ''', (username,)
        )
        user = cursor.fetchone()
        return user
