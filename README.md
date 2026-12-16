# 🎓 Unstud — Academic Portal & Course Management API

A high-performance, cleanly architected backend API built with **Django** and **Django REST Framework (DRF)** for managing academic courses, lectures, student enrollments, and role-based task submissions.

Designed with a strong focus on **decoupled business logic**, **query optimization**, and **automated testing**.

---

## ✨ Key Architectural Highlights

* **Decoupled Business Logic (`Services Layer`):** Core operational rules are isolated inside `TasksServices` using atomic database transactions (`transaction.atomic`), ensuring strict field-level integrity between instructors and students.
* **User-Centric Ownership & Role Security:** Clean separation between role-based access control (`permission.py`) and data validation (`validators.py`), preventing unauthorized field manipulation.
* **Optimized Database Access (Zero N+1):** Engineered relational modeling (`Subject` → `Lectures`, and M:M enrollment via an indexed junction model `Item` with `UniqueConstraint`) paired with `select_related` / `prefetch_related` and monitored via `django-silk`.
* **Custom File Validation:** Includes a reusable `@deconstructible` `MaxFileSizeValidator` to enforce strict upload size limits across lectures, assignments, and student project submissions.
* **Automated Test Suite:** Core logic, validators, and endpoint permissions verified with `pytest` and `factory_boy`.

---

## 🛠️ Tech Stack

* **Backend:** Python 3, Django, Django REST Framework (DRF)
* **Authentication:** JWT / Session-based Role Authentication
* **Database:** PostgreSQL / SQLite (Local Development)
* **Performance & Profiling:** `django-silk`
* **Testing:** `pytest`, `pytest-django`, `factory_boy`

---

## 📂 Project Structure

```text
Unstud/
├── curriculum/
│   ├── BasicModels/        # Core relational models (Subject, Lectures, Item, Tasks)
│   ├── BusinessLogic/      # Decoupled service layer (TasksServices)
│   ├── Tests/              # Pytest suite (services, validators, views, permissions)
│   ├── factory.py          # factory_boy data factories
│   ├── permission.py       # Custom DRF role & object permissions
│   ├── serializer.py       # Nested & optimized serializers
│   ├── validators.py       # Custom reusable validators (MaxFileSizeValidator)
│   └── views.py            # API endpoints
├── unstud/                 # Project settings & root URL configuration
├── pytest.ini              # Pytest configuration
└── manage.py
