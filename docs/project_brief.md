# Project Brief: BikeEase Generative AI Advertisement Generator

## Overview

BikeEase wants to automate selected marketing and advertising tasks using Large Language Models (LLMs).
The goal is to generate persuasive advertisements from structured campaign inputs such as bike
specifications, discount offers, target riders, and promotional themes.

## Project statement

Develop a Generative AI-powered advertisement generation system using LLMs and LangChain to create
promotional content for BikeEase rental services.

## Required tasks

1. Understand how Generative AI and LLMs can support automated marketing.
2. Design an ad generation pipeline that accepts:
   - bike specifications,
   - discount options,
   - marketing themes,
   - target audience,
   - tone,
   - call to action.
3. Build an LLM-based ad generator:
   - use LangChain-style prompt templates,
   - support Hugging Face text-generation models,
   - avoid paid API dependency,
   - experiment with baseline and tuned prompts.
4. Evaluate and optimize:
   - test ad variations,
   - evaluate relevance, persuasiveness, CTA quality, promotion presence, and brand fit,
   - compare model/prompt combinations.

## GitHub implementation note

This repository includes a lightweight deterministic demo generator so the project can run without
downloading LLM weights. Optional Hugging Face generation is available for local experimentation.
