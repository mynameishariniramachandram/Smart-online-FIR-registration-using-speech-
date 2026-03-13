from django.db import models

# Fake Aadhar Dataset (for Public login)
AADHAR_DATASET = {
    "123456789012": {"name": "Harini Kola", "city": "Hyderabad", "phone": "8999170417"},
    "987654321098": {"name": "Rahul Sharma", "city": "Hyderabad", "phone": "9876543210"},
    "112233445566": {"name": "Priya Reddy", "city": "Secunderabad", "phone": "9988776655"},
    # Add more if you want
}

class FIRCase(models.Model):
    CASE_TYPES = [
        ('theft', 'Theft'),
        ('robbery', 'Robbery'),
        ('criminal', 'Criminal Case'),
        ('domestic_violence', 'Domestic Violence'),
        ('harassment', 'Harassment (Women Safety)'),
    ]

    aadhar_number = models.CharField(max_length=12)
    complainant_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    complaint_text = models.TextField()
    case_type = models.CharField(max_length=20, choices=CASE_TYPES)
    city = models.CharField(max_length=50, default="Hyderabad")
    status = models.CharField(max_length=20, default="Pending")  # Pending, Assigned, Investigating
    assigned_police = models.CharField(max_length=100, blank=True)
    updates = models.TextField(blank=True)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"FIR - {self.aadhar_number} ({self.case_type})"