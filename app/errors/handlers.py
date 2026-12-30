from flask import Flask, render_template

def register_error_handlers(app: Flask) -> None:
    @app.error_handler(403)
    def forbidden(_error):
        return render_template("errors/403.html"), 403
    
    @app.error_handler(404)
    def not_found(_error):
        return render_template("errors/404.html"), 404
    
    @app.error_handler(500)
    def internal_error(_error):
        return render_template("errors/500.html"), 500