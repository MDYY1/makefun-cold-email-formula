"""Cold Email Formula: writes the line to /output/entry.txt."""
import pathlib

TEXT = """Subject: {{pain}} at {{company}}
Alt subject: Re: {{pain}} at {{company}}

Hi {{first_name}}, you are hiring a {{role}}, which usually means {{pain}} just became someone's full-time job.

We take {{pain}} off that plate in {{timeframe}}. At {{customer}} it went from {{before}} to {{after}}.

Is 15 minutes on {{day}} worth it? If not, say so and I will send the {{pain}} checklist we use, free, and close the loop.

Follow-up, day 4: the checklist is attached, still free. Day 9: last note from me; {{pain}} at {{company}} stays on my list either way."""


def write_entry() -> None:
    target = pathlib.Path("/output")
    target.mkdir(exist_ok=True, parents=True)
    (target / "entry.txt").write_text(TEXT, encoding="utf-8")


write_entry()
