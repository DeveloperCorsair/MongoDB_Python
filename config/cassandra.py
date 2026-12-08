from cassandra.cluster import Cluster
from cassandra.auth import PlainTextAuthProvider

cloud_config = {'secure_connect_bundle': '<<PATH/TO>>/secure-connect-mercado_livre.zip'}
auth_provider = PlainTextAuthProvider('token', 'YOUR_TOKEN')

cluster = Cluster(cloud=cloud_config, auth_provider=auth_provider)
session = cluster.connect()

print('Connected to Astra DB')