#!/usr/bin/env python3
"""Generate personalized invitations from a text template."""

import logging
import os


def generate_invitations(template, attendees):
    """Generate sequential invitation files for a list of attendees."""
    if not isinstance(template, str):
        logging.error(
            "Invalid template type: expected str, got %s.",
            type(template).__name__
        )
        return

    if not isinstance(attendees, list):
        logging.error(
            "Invalid attendees type: expected list, got %s.",
            type(attendees).__name__
        )
        return

    for attendee in attendees:
        if not isinstance(attendee, dict):
            logging.error(
                "Invalid attendee type: expected dict, got %s.",
                type(attendee).__name__
            )
            return

    if not template:
        logging.error("Template is empty, no output files generated.")
        return

    if not attendees:
        logging.error("No data provided, no output files generated.")
        return

    placeholders = (
        "name",
        "event_title",
        "event_date",
        "event_location"
    )

    for index, attendee in enumerate(attendees, start=1):
        invitation = template

        for placeholder in placeholders:
            value = attendee.get(placeholder)

            if value is None:
                value = "N/A"

            invitation = invitation.replace(
                "{" + placeholder + "}", str(value)
            )

        filename = f"output_{index}.txt"

        if os.path.exists(filename):
            logging.warning("File already exists: %s", filename)
            continue

        try:
            with open(filename, "x", encoding="utf-8") as file:
                file.write(invitation)
        except OSError as error:
            logging.error("Unable to write %s: %s", filename, error)
