# EdTech API — Django REST Framework Backend

A modular Django REST Framework API system for an EdTech company that manages **Vendors**, **Products**, **Courses**, **Certifications**, and their **mappings**.

---

## 🚀 Features

- **Modular App Architecture** — Each entity lives in its own Django app
- **APIView-Based CRUD** — All endpoints use `APIView` (no ViewSets, GenericAPIView, Mixins, or Routers)
- **Swagger & ReDoc Documentation** — Auto-generated via `drf-yasg`
- **Comprehensive Validation** — Unique codes, duplicate mapping prevention, single-primary-per-parent constraints
- **Query Parameter Filtering** — Filter products by vendor, courses by product, certifications by course
- **Admin Panel** — All models registered with search, filter, and display configuration
- **Abstract Base Model** — Shared `TimeStampedModel` for automatic `created_at`/`updated_at` timestamps

---

## 📦 Installed Apps

The project is structured into multiple decoupled apps as listed in `settings.py`:

```python
INSTALLED_APPS = [
    # ... django default and third party apps ...
    'vendor',
    'product',
    'course',
    'certification',
    'vendor_product_mapping',
    'product_course_mapping',
    'course_certification_mapping',
]
```

---

## 📁 Project Structure

```
ai_crets_project/
├── manage.py 
├── requirements.txt 
├── README.md
├── edtech_api/              # Django project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   ├── asgi.py
│   └── base_model.py       # Abstract TimeStampedModel
├── vendor/                  # Vendor master app
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py 
│   └── tests.py            # Unit tests
├── product/                 # Product master app
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py            # Unit tests
├── course/                  # Course master app
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py            # Unit tests
├── certification/           # Certification master app
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py            # Unit tests
├── vendor_product_mapping/  # Vendor ↔ Product mapping
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py            # Unit tests
├── product_course_mapping/  # Product ↔ Course mapping
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py            # Unit tests
└── course_certification_mapping/  # Course ↔ Certification mapping
    ├── models.py
    ├── serializers.py
    ├── views.py
    ├── urls.py
    ├── admin.py
    └── tests.py            # Unit tests
```

---

## 🛠️ Setup & Installation

### 1. Clone the Repository

```bash
git clone <repo-url>
cd ai_crets_project
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create a Superuser (optional, for admin panel)

```bash
python manage.py createsuperuser
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

### 7. Load Seed Data (Optional)

You can quickly populate the database with sample records to test the API out-of-the-box, or add custom records via the Django admin panel:

```bash
python manage.py loaddata sample_data.json
```

---

## 📖 API Documentation

The Swagger documentation automatically provides detailed specifications for all REST endpoints, which includes:
- request body schemas
- response schemas
- query parameters
- HTTP status codes

| URL | Description |
|---|---|
| `/swagger/` | Swagger UI (interactive) |
| `/redoc/` | ReDoc UI (read-only) |
| `/swagger.json` | OpenAPI JSON spec |
| `/swagger.yaml` | OpenAPI YAML spec |
| `/admin/` | Django Admin Panel |

---

## 📡 API Endpoints

### Master APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/vendors/` | List all vendors |
| POST | `/api/vendors/` | Create a new vendor |
| GET | `/api/vendors/{id}/` | Get vendor by ID |
| PUT | `/api/vendors/{id}/` | Full update vendor |
| PATCH | `/api/vendors/{id}/` | Partial update vendor |
| DELETE | `/api/vendors/{id}/` | Delete vendor |
| GET | `/api/products/` | List all products |
| POST | `/api/products/` | Create a new product |
| GET | `/api/products/{id}/` | Get product by ID |
| PUT | `/api/products/{id}/` | Full update product |
| PATCH | `/api/products/{id}/` | Partial update product |
| DELETE | `/api/products/{id}/` | Delete product |
| GET | `/api/courses/` | List all courses |
| POST | `/api/courses/` | Create a new course |
| GET | `/api/courses/{id}/` | Get course by ID |
| PUT | `/api/courses/{id}/` | Full update course |
| PATCH | `/api/courses/{id}/` | Partial update course |
| DELETE | `/api/courses/{id}/` | Delete course |
| GET | `/api/certifications/` | List all certifications |
| POST | `/api/certifications/` | Create a new certification |
| GET | `/api/certifications/{id}/` | Get certification by ID |
| PUT | `/api/certifications/{id}/` | Full update certification |
| PATCH | `/api/certifications/{id}/` | Partial update certification |
| DELETE | `/api/certifications/{id}/` | Delete certification |

### Mapping APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/vendor-product-mappings/` | List all vendor-product mappings |
| POST | `/api/vendor-product-mappings/` | Create mapping |
| GET | `/api/vendor-product-mappings/{id}/` | Get mapping by ID |
| PUT | `/api/vendor-product-mappings/{id}/` | Full update mapping |
| PATCH | `/api/vendor-product-mappings/{id}/` | Partial update mapping |
| DELETE | `/api/vendor-product-mappings/{id}/` | Delete mapping |
| GET | `/api/product-course-mappings/` | List all product-course mappings |
| POST | `/api/product-course-mappings/` | Create mapping |
| GET | `/api/product-course-mappings/{id}/` | Get mapping by ID |
| PUT | `/api/product-course-mappings/{id}/` | Full update mapping |
| PATCH | `/api/product-course-mappings/{id}/` | Partial update mapping |
| DELETE | `/api/product-course-mappings/{id}/` | Delete mapping |
| GET | `/api/course-certification-mappings/` | List all course-certification mappings |
| POST | `/api/course-certification-mappings/` | Create mapping |
| GET | `/api/course-certification-mappings/{id}/` | Get mapping by ID |
| PUT | `/api/course-certification-mappings/{id}/` | Full update mapping |
| PATCH | `/api/course-certification-mappings/{id}/` | Partial update mapping |
| DELETE | `/api/course-certification-mappings/{id}/` | Delete mapping |

### Filtering via Query Parameters

```
GET /api/products/?vendor_id=1          → Products mapped to vendor 1
GET /api/courses/?product_id=2          → Courses mapped to product 2
GET /api/certifications/?course_id=3    → Certifications mapped to course 3
```

---

## ✅ Validation Rules

### Master Models
- `name` — Required, cannot be blank
- `code` — Required, must be unique per entity type

### Mapping Models
- **No duplicate pairs** — Same vendor-product / product-course / course-certification pair cannot exist twice
- **Single primary mapping** — Only ONE `primary_mapping=True` allowed per parent entity
  - Example: If Vendor A already has a primary product mapping, creating another primary mapping for Vendor A will fail
- **FK validation** — Referenced vendor/product/course/certification must exist

---

## 🧪 Example API Requests

### Create a Vendor

```bash
curl -X POST http://localhost:8000/api/vendors/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Microsoft", "code": "MSFT", "description": "Technology company"}'
```

### Create a Vendor-Product Mapping

```bash
curl -X POST http://localhost:8000/api/vendor-product-mappings/ \
  -H "Content-Type: application/json" \
  -d '{"vendor": 1, "product": 1, "primary_mapping": true}'
```

### Filter Products by Vendor

```bash
curl http://localhost:8000/api/products/?vendor_id=1
```

### Error Response Examples

The API returns helpful HTTP status codes and details when a request cannot be processed successfully:

- **400 Bad Request**: Input validation failures (e.g. missing fields, blank names)
- **404 Not Found**: Requesting a non-existent entity by ID
- **409 Conflict**: Duplicate mappings or single-primary-per-parent constraints

**Example (409 Conflict)**:
```json
{
  "non_field_errors": [
    "A primary product mapping already exists for this vendor."
  ]
}
```

---

## 🔬 Testing

To ensure the reliability of the endpoints, validation rules, and error handling, comprehensive unit test suites are available for each application under their respective `tests.py` files.

### 1. Run All Tests
Execute all unit tests across the entire project utilizing Django’s test runner:

```bash
python manage.py test
```

### 2. Example Test Case Configuration

Here is an example extracted directly from the system showing how tests are structured.

**File reference:** `certification/tests.py`

```python
from rest_framework import status
from rest_framework.test import APIClient
from django.test import TestCase

class CertificationAPITest(TestCase):
    """Test suite for Certification API endpoints."""

    def setUp(self):
        self.client = APIClient()

    def test_create_certification_success(self):
        """POST /api/certifications/ with valid data should create certification."""
        data = {"name": "GCP Professional", "code": "GCP-PCA", "description": "Google Cloud cert"}
        response = self.client.post("/api/certifications/", data, format="json")
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["name"], "GCP Professional")
        self.assertIn("id", response.data)
        self.assertIn("created_at", response.data)
```

---

## 📜 License

MIT License
