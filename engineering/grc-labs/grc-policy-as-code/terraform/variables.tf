variable "region" {
  type        = string
  description = "Synthetic AWS region used to construct the plan."
  default     = "eu-central-1"
}

variable "project_name" {
  type        = string
  description = "Short project identifier used in deterministic bucket names and tags."
  default     = "northstar-grc"

  validation {
    condition     = can(regex("^[a-z][a-z0-9-]{2,20}$", var.project_name))
    error_message = "project_name must be 3-21 lowercase alphanumerics or hyphens, starting with a letter."
  }
}

variable "environment" {
  type        = string
  description = "Synthetic deployment environment."
  default     = "dev"

  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "environment must be one of: dev, staging, prod."
  }
}
