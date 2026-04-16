# 1-mashq
class Plugin:
    def run(self):
        pass

class PluginA(Plugin):
    def run(self):
        print("Plugin A")

plugins = [PluginA()]
for p in plugins:
    p.run()
# 2-mashq
class Model:
    def save(self):
        print("Saved to DB")

class User(Model):
    def __init__(self, name):
        self.name = name
# 3-mashq
class Repo:
    def __init__(self):
        self.data = []

    def add(self, obj):
        self.data.append(obj)

    def get_all(self):
        return self.data
# 4-mashq
class UnitOfWork:
    def __init__(self):
        self.new = []

    def register(self, obj):
        self.new.append(obj)

    def commit(self):
        for obj in self.new:
            print("Saved", obj)
# 5-mashq
class UserRepo:
    def __init__(self):
        self.users = []

    def add(self, user):
        self.users.append(user)

class UserService:
    def __init__(self, repo):
        self.repo = repo

    def create_user(self, name):
        user = {"name": name}
        self.repo.add(user)
