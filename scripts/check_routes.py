from backend.main import app
from backend.api.leads import router as leads_router
from backend.api.scoring import router as scoring_router

print("===== Leads Router =====")
for route in leads_router.routes:
    print(getattr(route, "methods", None), route.path)

print("\n===== Scoring Router =====")
for route in scoring_router.routes:
    print(getattr(route, "methods", None), route.path)

print("\n===== Main App Routes =====")
for route in app.routes:
    print(getattr(route, "methods", None), route.path)
