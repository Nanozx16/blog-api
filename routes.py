from flask import Blueprint, jsonify, request
from models import db, Post

bp = Blueprint("posts", __name__)

@bp.route("/posts", methods=["GET"])
def list_posts():
    return jsonify([{"id": p.id, "title": p.title} for p in Post.query.all()])
