import mongoengine

def connect_db():
    mongoengine.connect(db='iaPlatforme', host='localhost', port=27017)
