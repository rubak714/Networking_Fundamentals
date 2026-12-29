# 🔌 Networking Fundamentals · A connection or a wrong address?

**A 404 is a useful clue.** This project separates an SSH configuration check from a small HTTP experiment.

[![Lab checks](https://github.com/rubak714/Networking_Fundamentals/actions/workflows/check.yml/badge.svg)](https://github.com/rubak714/Networking_Fundamentals/actions/workflows/check.yml)
[Original notebook](docs/original-notes.md) · [Practice sheet](docs/practice.md) · [Check history](https://github.com/rubak714/Networking_Fundamentals/actions)

## 🌍 The real problem, and who it helps

When a page fails after deployment, I want to know whether a server answered. A wrong route and an unreachable service need different checks.

## 🧒 How I would explain it to a 10-year-old

You ring the bell and someone answers, “No parcel here.” That tells you more than a bell that never rings.

## 🧩 How it works

```mermaid
flowchart LR
  A[SSH example] --> B[ssh -G reads settings locally]
  C[Python client] --> D[Temporary localhost server]
  D --> E[200 health]
  D --> F[404 wrong path]
```

The [SSH example](ssh_config.example) describes a local forward. Port 2222 would carry SSH. Local port 18080 would forward to port 8080 on the far side. `ssh -G` only prints the settings. The [HTTP test](check.py) uses a separate temporary port on `127.0.0.1`.

## 🛠️ Tools I used, and why

- OpenSSH lets me inspect a single example file without changing my own SSH configuration.
- Python starts a local HTTP server per request and closes it afterwards.
- GitHub Actions repeats the [four checks](test_check.py) on Linux.

## 🚀 Try it yourself

From the repository root, run these commands. Python 3.10+ and the OpenSSH client are enough. No keys, server account or Python packages are needed.

```sh
ssh -G -F ssh_config.example parcel-lab
python check.py
python -m unittest -v
```

## 📊 Results to check

| Observation | Meaning |
| --- | --- |
| `hostname 127.0.0.1` and `port 2222` | The example host block was read |
| `/health` returns 200 | The demo recognises this route |
| `/wrong` returns 404 | An HTTP server answered, but the path was missing |

Neither request travels through SSH. No tunnel is opened.

## 🌱 What I learned, and my proof

A 404 alone cannot tell me which server replied. I would check the requested host and path before changing firewall settings.

**Personal run still open.** The [practice sheet](docs/practice.md) gives me a change to predict, test and explain. Automated checks and my own screenshots are separate evidence.

## 🚧 What is left

Compare the output with a real tunnel in a separately authorised practice environment. No live SSH connection is part of this exercise.

## 🙋 Who did what

| Who | Contribution |
| --- | --- |
| Rubaiya Kabir Pranti | Project owner and human contributor. Chose the direction, made project decisions and contributed analysis. |
| Claude (AI assistant) | Assisted with earlier portfolio work and the documentation style used as a reference here. |
| OpenAI Codex (AI assistant) | Prepared this lab refresh, implementation, automated checks and documentation. |

[Kubernetes notebook](how_kubernetes_works/README.md) · [Earlier packaging notes](real_time_project/README.md) · [OpenSSH client manual](https://man.openbsd.org/ssh)
