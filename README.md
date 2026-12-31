# computation-and-allied-topics
# Varignon's Theorem: Geometric Proof and Computational Verification

## Introduction

This project presents Varignon's theorem, which states that the four midpoints of an arbitrary quadrilateral form a parallelogram when joined consecutively. It develops the result through a classical geometric argument and an equivalent coordinate-based vector identity.

## Purpose

The purpose of this project is to compare complementary approaches to mathematical demonstration and verification. It includes a geometric proof, a Lean 4 formalization supported by Mathlib, and symbolic implementations using Python and SymPy and MATLAB's Symbolic Math Toolbox. A Python orchestration script illustrates how these tools can be coordinated in one verification workflow.

Lean 4 is the formal proof component: its kernel checks the proof term. SymPy and MATLAB provide symbolic computational checks; their successful execution is supporting computational evidence, not a substitute for Lean's formal verification.

## Main Project files

```text
mathematical-proofs/
├── README.md
├── Varignon.lean
├── varignon_check.py
├── varignon_check.m
└── check_varignon.py
