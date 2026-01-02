# Research: Todo In-Memory Python Console App

## Decision: Python Version and Dependencies
**Rationale**: Using Python 3.11 with standard library only to maintain simplicity and meet Phase I requirements
**Alternatives considered**:
- Python 3.9/3.10 (selected 3.11 for latest features)
- External dependencies like Click for CLI (rejected to maintain simplicity)

## Decision: Application Architecture
**Rationale**: Clean architecture with separation of concerns (models, services, CLI) to ensure maintainability
**Alternatives considered**:
- Single file application (rejected for maintainability)
- Framework-based approach (rejected for simplicity)

## Decision: Data Storage
**Rationale**: In-memory storage using Python lists/dictionaries to meet Phase I constraints
**Alternatives considered**:
- File-based storage (rejected as violates "no persistence" requirement)
- Database (rejected as violates Phase I requirements)

## Decision: CLI Framework
**Rationale**: Using built-in input() and print() functions for simplicity, with potential for enhancement later
**Alternatives considered**:
- argparse module (selected basic input for simplicity)
- Click library (rejected to avoid dependencies)

## Decision: Testing Strategy
**Rationale**: Using pytest for comprehensive test coverage across all layers
**Alternatives considered**:
- unittest (selected pytest for better features)
- No testing (rejected for quality assurance)