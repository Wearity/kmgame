from environs import Env

env = Env()
env.read_env()

TOKEN = env.str('TOKEN')
admins_list = [7084728513, 5559824474, 2102695385]
