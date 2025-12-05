
#   BASE CLASS  (Task 1 + Task 2 + Task 4)

class Database:
    # stores single instance for each DB type
    _instances = {}

    def __new__(cls, server, port):
        # For each subclass only one instance will exist
        if cls not in cls._instances:
            instance = super().__new__(cls)
            cls._instances[cls] = instance
        return cls._instances[cls]

    def __init__(self, server, port):
        # store server/port once for reused objects
        if not hasattr(self, "server"):
            self.server = server
        if not hasattr(self, "port"):
            self.port = port

    def connect(self):
        raise NotImplementedError("Subclasses must override connect()")

#   SUBCLASSES  (Task 1 + Task 3)

class OrdersDB(Database):
    def connect(self):
        print(f"Connecting to Orders database at {self.server}:{self.port}...")


class CacheDB(Database):
    def connect(self):
        print(f"Connecting to Cache database at {self.server}:{self.port}...")


class AnalyticsDB(Database):
    def connect(self):
        print(f"Connecting to Analytics database at {self.server}:{self.port}...")


#  (Task 4: Connection Reuse)

# PostgreSQL (Orders)
o1 = OrdersDB("10.0.0.1", 5432)
o1.connect()

o2 = OrdersDB("10.0.0.1", 5432)
o2.connect()

print("Orders same connection?", o1 is o2)   


# Redis (Cache)
c1 = CacheDB("10.0.0.2", 6379)
c1.connect()

c2 = CacheDB("10.0.0.2", 6379)
c2.connect()

print("Cache same connection?", c1 is c2)   


# Elasticsearch (Analytics)
a1 = AnalyticsDB("10.0.0.3", 9200)
a1.connect()

a2 = AnalyticsDB("10.0.0.3", 9200)
a2.connect()

print("Analytics same connection?", a1 is a2)  
