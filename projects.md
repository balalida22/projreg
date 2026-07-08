## **Project-001 Score Visulization**

Date: 20260127

Remote: `git@github.com:balalida22/score-visualization.git`

This project visualizes score distributions using a bar chart. It reads data from a CSV file, processes it with pandas, and generates a plot using matplotlib.

**Skills**: pandas, matplotlib

## **Project-002 Eng Email Sender**

Date: 20260225

Remote: `git@github.com:balalida22/eng-server-utils.git`

This project provides two Python scripts for sending emails via the Cambridge SMTP server (`smtp.cam.ac.uk`).  

1. **`email_MVP.py`**  
   - A minimal working example (MVP) for sending a test email.  
   - Hardcoded sender/recipient details, subject, and body.  
   - Directly connects to the SMTP server, starts TLS, and sends the email.  

2. **`send_email.py`**  
   - A feature-rich script with command-line arguments:  
     - `--from_email`, `--to_email`, `--subject` (required).  
     - Optional `--sender-name` for display name.  
   - Automatically appends `@cam.ac.uk` to email addresses if missing.  
   - Reads the email body from standard input and includes a confirmation prompt before sending.  
   - Handles errors (e.g., SMTP exceptions) and provides feedback.  

**Skills**: `smtplib` and `email.message.EmailMessage` for email construction and transmission.

## **Project-003 concat**

Date: 20260225

Remote: `git@github.com:balalida22/concat.git`

The `concat` tool aggregates human-readable source files (code, config, docs) from a project directory into a single annotated text output. It helps developers review all textual assets in a structured format, with optional file tree summaries and error handling for inaccessible files.  

- **Core Modules**:  
    - `collect_files`: Scans directories, filters files by extensions/ignores, and excludes binaries/large files.  
    - `render_file`: Reads file content with UTF-8 encoding, replacing errors with placeholders.  
    - `build_tree`: Generates a hierarchical file tree summary.  
- **Entry Point**: The `main()` function parses CLI args, orchestrates file collection, and outputs results.  
- **Dependencies**: `argparse`, `pathlib`, and `fnmatch` for argument parsing, path handling, and pattern matching.  

**Skills** :  `argparse`, `pathlib`, `fnmatch`

## **Project-004 MIDI-writer**

Date: 20260219(MVP)-20260228

Remote: `git@github.com:balalida22/MIDI-writer.git`

A lightweight Python suite for creating music via keyboard input, combining calibration, recording, rhythm correction, and MIDI/WAV generation.  

**Key Components:**  
1. **CALIBRATIONTOOL.py**: Measures finger-lift latency to calculate `DURATION_OFFSET` for timing precision.  
2. **MIDI_RECORDER.py**: Captures melodies using keyboard (A-K for white keys, W/E/T/Y/U for black keys), with real-time audio feedback and quantization to 0.25/0.5/1.0 beat steps.  
3. **TEMPOFIXER.py**: Adjusts note durations post-recording via manual re-tapping, saving to `melody_data_fixed.json`.  
4. **MUSIC_GENERATOR.py**: Converts JSON note data into MIDI files and renders WAVs using FluidSynth and a SoundFont (.sf2).  

**Workflow:**  
Calibrate → Record → Fix rhythm → Generate MIDI/WAV.  
Data stored in `melody_data.json` (raw) and `melody_data_fixed.json` (processed).  

**Skills:** :`fluidsynth`, `midiutil`, `midi2audio`, `.sf2` SoundFont file.  

## **Project-005 JobApp**

Date: 20260226(MVP)-20260303

Remote: `none`

This project is a **CV and cover letter generator** for internship applications, leveraging **Typst** templates and the **Claude API**.  

**Skills** : `typst`, `Claude API`


## **Project-006 Specifier**

Date: 20260306

Remote: `git@github.com:balalida22/specifier.git`

A tool to convert vague prompts into detailed, actionable instructions using local AI models via Ollama. It allows iterative refinement of prompts based on user feedback.  

> Why llama3.1:8b?  
Balances specificity and clarity, avoiding scaffolding language common in smaller models while preventing vagueness in larger ones.

**Skills** : `Ollama`

## **Project-007 Docs Download**

Date: 20260316

Remote: `git@github.com:balalida22/docs-download.git`

A tool to scrape documentation from the Cambridge Battlecode website, converting HTML pages to clean Markdown for offline use or integration with LLMs.  

 
- **Browser Automation**: Uses Playwright to launch a headless Chromium browser and scrape pages.  
- **Content Extraction**: Isolates main article content (skips navigation/sidebar elements).  
- **Markdown Conversion**: Transforms HTML to Markdown using `html2text`, with customizable formatting.  
- **Output Organization**: Saves files in `battlecode_game_rules/` with filenames derived from URLs (e.g., `getting-started_installation.md`).  


**Skills** : `html2text`, `playwright`, `chromium`

## **Project-008 ResearchApp**

Date: 20260320

Remote: `none`

Streamlines research application processes by tailoring CVs and generating application emails using the Claude API. Targets University of Cambridge Engineering undergraduates applying to research roles, PhDs, or RA positions.

## **Project-009 Focus Search**

Date: 20260225(MVP)-20260324

Remote: `git@github.com:balalida22/focus-search.git`

This project provides terminal-based tools for searching videos from **YouTube** and **Bilibili**. It includes two modules (`ytsearch.py` and `bilisearch.py`) with shared architecture for API interaction, caching, and result formatting, but distinct implementations for each platform.


1. **YouTube Search (`ytsearch.py`)**  
   - **API Integration**: Uses YouTube Data API v3 for searching videos and fetching metadata (title, channel, date, views).  
   - **Caching**: Stores search results and pagination tokens to reduce redundant API calls.  
   - **Filtering**: Supports sorting by relevance, view count, date, or rating, and filtering by video duration (short/medium/long).  
   - **Stats Fetching**: Batch retrieves video statistics (views, duration) via the `videos.list` endpoint.  
   - **Error Handling**: Manages API quotas, invalid keys, and network failures.  

2. **Bilibili Search (`bilisearch.py`)**  
   - **API Integration**: Directly interacts with Bilibili's API (exact endpoints not shown) for video metadata.  
   - **Caching**: Similar to YouTube, with token-based pagination for efficient browsing.  
   - **User Filters**: Allows sorting by relevance, date, or custom criteria, with duration filters.  

3. **Shared Utilities**  
   - **Formatting Functions**: `fmt_views`, `fmt_date`, and `fmt_duration` standardize numeric and temporal displays.  
   - **Terminal UI**: Clean output with horizontal rules (`hr()`) and structured result listings.  
   - **Command-Line Args**: Supports optional API key input via environment variables or prompts.  

Both modules are designed as standalone scripts but could be integrated into a unified application for cross-platform video search.

**Skills** : `HTTP requests`, `json processing`, `args parsing`, `regex`, `dot_env`, `API`

## **Project-010 OpenClaw-Shell**

Date: 20260320(MVP)-20260327

Remote: `git@github.com:balalida22/OpenClaw-Shell.git`

The **MVP Terminal AI Agent** is a command-line interface (CLI) tool that leverages either a **local LLM (via Ollama)** or **Claude API** to execute terminal commands. It enables users to perform tasks like file management, system monitoring, network operations, and media processing while ensuring safety through **user confirmation** before executing commands.  
 
- **Dual Backend Support**: Uses Ollama for local LLMs (e.g., `mistral-nemo`) or Claude API (via `ANTHROPIC_API_KEY`).  
- **Strict Command Workflow**: Outputs only `COMMAND:` or `FINISH:` lines, enforcing single-command execution and live output streaming.  
- **Skill-Based Capabilities**: Handles file system tasks, networking (e.g., `wget`, `curl`), Python development, Git, and system monitoring (e.g., `top`, `free -h`).  
- **Safety & Feedback**: Prompts users to confirm commands and provides real-time execution results.  

**Files**:  
- `main.py`: Agent loop and command execution.  
- `agent.md`: Defines output format and workflow rules.  
- `SKILL.md`: Lists available commands (e.g., `ps aux`, `git`, `yt-dlp`).  
- `examples.txt`: Demonstrates user prompts and expected agent responses.  

**Skills** : `AI Agents`, `json return`, `dot_env`, `ollama`, `Claude API`


## **Project-011 Project Aware LLM agent**

Date: 20260317(MVP)-20260326

Remote: `git@github.com:balalida22/project-aware-agent.git`

An agent that indexes project files and answers code-related questions using local (Ollama) or cloud (Claude API) models.  

**Key Features**:  
- **RAG Mode**:  
  - Indexes files into text chunks.  
  - Embeds chunks via Ollama's `nomic-embed-text` model.  
  - Uses cosine similarity to retrieve relevant chunks for queries.  
  - Best for factual questions (e.g., "Where is X defined?").  

- **Agent Mode**:  
  - Provides tools (`list_files`, `read_file`, `search_files`) for exploratory queries.  
  - LLM decides which files to read via a multi-turn tool-use loop.  
  - Optimized for complex tasks (e.g., "Refactor X to do Y").  

**Architecture**:  
- **File Walker**: Discovers and filters indexable files.  
- **Chunker**: Splits files into overlapping chunks.  
- **RAG/Agent Logic**: Embeds chunks or uses tools to answer queries.  


**Skills** : `nomic-embed-text`, `ollama`, `Claude API`, `AI agent`

## **Project-012 AI agent front-end interface**

## **Project-013 Unified LLM Call Library**

## **Project-014 Website link extract**

