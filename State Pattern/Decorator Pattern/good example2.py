from abc import ABC, abstractmethod
import time


# ==========================
# Component
# ==========================

class Service(ABC):

    @abstractmethod
    def execute(self, user, data):
        pass


# ==========================
# Concrete Component
# ==========================

class UserProfileService(Service):

    def execute(self, user, data):
        print("Fetching user profile from database...")
        return f"Profile Data for {data}"


# ==========================
# Base Decorator
# ==========================

class ServiceDecorator(Service):

    def __init__(self, service):
        self.service = service

    def execute(self, user, data):
        return self.service.execute(user, data)


# ==========================
# Security Decorator
# ==========================

class SecurityDecorator(ServiceDecorator):

    def execute(self, user, data):

        print("[SECURITY] Authenticating User")

        if user != "admin":
            raise Exception("Unauthorized User")

        return self.service.execute(user, data)


# ==========================
# Logging Decorator
# ==========================

class LoggingDecorator(ServiceDecorator):

    def execute(self, user, data):

        print(f"[LOG] Request Started")

        result = self.service.execute(user, data)

        print(f"[LOG] Request Completed")

        return result


# ==========================
# Monitoring Decorator
# ==========================

class MonitoringDecorator(ServiceDecorator):

    def execute(self, user, data):

        start = time.time()

        result = self.service.execute(user, data)

        end = time.time()

        print(
            f"[MONITORING] Execution Time = {end-start:.5f} seconds"
        )

        return result


# ==========================
# Auditing Decorator
# ==========================

class AuditDecorator(ServiceDecorator):

    def execute(self, user, data):

        print(
            f"[AUDIT] User '{user}' accessed record '{data}'"
        )

        return self.service.execute(user, data)


# ==========================
# Caching Decorator
# ==========================

class CacheDecorator(ServiceDecorator):

    cache = {}

    def execute(self, user, data):

        if data in self.cache:

            print("[CACHE] Returning Cached Result")

            return self.cache[data]

        result = self.service.execute(user, data)

        self.cache[data] = result

        print("[CACHE] Saving Result in Cache")

        return result


# ==========================
# Client Code
# ==========================

service = UserProfileService()

service = LoggingDecorator(service)

service = MonitoringDecorator(service)

service = CacheDecorator(service)

service = AuditDecorator(service)

service = SecurityDecorator(service)


# ==========================
# First Call
# ==========================

result = service.execute(
    user="admin",
    data="User123"
)

print("\nResult:", result)

print("\n" + "="*50)

# ==========================
# Second Call
# ==========================

result = service.execute(
    user="admin",
    data="User123"
)

print("\nResult:", result)

"""
    Real Industry Mapping
Decorator	Real-world Example
SecurityDecorator	JWT Validation, OAuth
LoggingDecorator	ELK, Splunk Logs
MonitoringDecorator	Prometheus, Datadog
CacheDecorator	Redis
AuditDecorator	Banking audit trails
UserProfileService	Actual business logic
"""