name: Pull Request Template
description: Standard PR template for LocalConnect
title: "[PR] "
body:
  - type: markdown
    attributes:
      value: |
        ## Pull Request Checklist

        **Before submitting, ensure all items are checked:**

  - type: checkboxes
    id: prerequisites
    attributes:
      label: Prerequisites
      options:
        - label: Gate A (M-0 Design Acceptance) is satisfied for this work
          required: true
        - label: Explicit M-1 authorization granted by project owner
          required: true
        - label: Related issue/PR referenced in description
          required: true

  - type: checkboxes
    id: code-quality
    attributes:
      label: Code Quality
      options:
        - label: Code follows Kotlin style guide and project conventions
          required: true
        - label: No custom cryptographic implementations
          required: true
        - label: All inputs validated; no silent trust of network data
          required: true
        - label: Module boundaries respected (Clean Architecture)
          required: true
        - label: Permissions requested at point of use only
          required: true
        - label: Background execution uses WorkManager / Foreground Services correctly
          required: true

  - type: checkboxes
    id: testing
    attributes:
      label: Testing
      options:
        - label: Unit tests written for new functionality
          required: true
        - label: Integration tests written where applicable
          required: true
        - label: All existing tests pass (`./gradlew test`)
          required: true
        - label: Lint passes (`./gradlew lint`)
          required: true
        - label: Detekt/Ktlint pass (if configured)
          required: false
        - label: Manual testing performed on device/emulator
          required: true

  - type: checkboxes
    id: documentation
    attributes:
      label: Documentation
      options:
        - label: AGENTS.md updated if agent behavior changed
          required: false
        - label: Architecture docs updated if structure changed
          required: false
        - label: Decision register updated for new decisions
          required: false
        - label: Feature register updated with FEAT-ID status
          required: false
        - traceability-matrix.md updated
          required: false
        - label: Code comments for complex logic
          required: false

  - type: checkboxes
    id: security
    attributes:
      label: Security
      options:
        - label: No private keys, credentials, or secrets in code
          required: true
        - label: No plaintext logging of sensitive data
          required: true
        - label: Network data validated and bounded before processing
          required: true
        - label: Peer authentication verified before private communication
          required: true
        - label: Mutual approval enforced for trusted connections
          required: true

  - type: textarea
    id: description
    attributes:
      label: Description
      description: What does this PR do? Why? Link to related issue/decision.
      placeholder: |
        Fixes #123
        Implements FEAT-005: Identity Manager
        Related to D-008, F-008
      render: markdown
    validations:
      required: true

  - type: textarea
    id: testing-evidence
    attributes:
      label: Testing Evidence
      description: Commands run, output, screenshots, device/API tested
      placeholder: |
        ./gradlew test --tests "com.localconnect.identity.*"
        ./gradlew connectedAndroidTest
        Tested on Pixel 7 (API 34) + Pixel 8 (API 35)
      render: markdown
    validations:
      required: true

  - type: textarea
    id: breaking-changes
    attributes:
      label: Breaking Changes
      description: Any breaking API, database, or protocol changes? Migration plan?
      placeholder: "None" 
      render: markdown
    validations:
      required: false