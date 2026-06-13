from flask import Blueprint

from controllers.user_controller import (
    register,
    login,
    get_users,
    delete_user
)

user_routes = Blueprint(
    "user_routes",
    __name__
)

user_routes.route(
    "/register",
    methods=["POST"]
)(register)

user_routes.route(
    "/login",
    methods=["POST"]
)(login)

user_routes.route(
    "/",
    methods=["GET"]
)(get_users)

user_routes.route(
    "/<int:id>",
    methods=["DELETE"]
)(delete_user)

