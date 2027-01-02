from routes import home

def register_routes(app):

    app.add_url_rule("/","home",home.index)

    app.add_url_rule("/upload","upload",home.upload,methods=["POST"])