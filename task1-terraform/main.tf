# Name: [Friend's Name]
# Contact: [Friend's Email/LinkedIn]

terraform {
  required_version = ">= 1.5.0"
  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 5.0"
    }
  }
}

variable "project_id" {
  description = "The GCP project ID"
  type        = string
}

variable "region" {
  description = "The GCP region for BigQuery dataset"
  type        = string
  default     = "asia-south1"
}

variable "bucket_name" {
  description = "The name of the GCS bucket"
  type        = string
}

# GCS Bucket (D0 Raw Landing)
resource "google_storage_bucket" "d0_raw_landing" {
  name                        = var.bucket_name
  location                    = var.region
  uniform_bucket_level_access = true
  
  versioning {
    enabled = true
  }
}

# BigQuery Dataset (D1 Staged/Enforced)
resource "google_bigquery_dataset" "d1_staged_enforced" {
  dataset_id                  = "d1_staged_enforced"
  project                     = var.project_id
  location                    = var.region
  default_table_expiration_ms = 7776000000 # 90 days in milliseconds
  delete_contents_on_destroy  = false
}

# IAM for pipeline-sa on Bucket (Least Privilege)
resource "google_storage_bucket_iam_member" "pipeline_sa_bucket_creator" {
  bucket = google_storage_bucket.d0_raw_landing.name
  role   = "roles/storage.objectCreator"
  member = "serviceAccount:pipeline-sa@${var.project_id}.iam.gserviceaccount.com"
}

# IAM for pipeline-sa on BigQuery Dataset (Least Privilege)
resource "google_bigquery_dataset_iam_member" "pipeline_sa_bq_editor" {
  dataset_id = google_bigquery_dataset.d1_staged_enforced.dataset_id
  project    = var.project_id
  role       = "roles/bigquery.dataEditor"
  member     = "serviceAccount:pipeline-sa@${var.project_id}.iam.gserviceaccount.com"
}
