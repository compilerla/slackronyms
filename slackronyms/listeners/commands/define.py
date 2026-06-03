import json
from datetime import datetime as dt
from logging import Logger

from slack_bolt import Ack, Respond


def define_callback(command, ack: Ack, respond: Respond, logger: Logger):
    logger.debug(command)

    # TODO: DETERMINE HOW TO HANDLE REMOTE STORAGE OF THIS JSON FILE

    # load the current list of terms into a dict
    with open("data/terms.json", mode="r", encoding="utf-8") as read_file:
        terms = json.load(read_file)

    # split command text at the first colon (if any) and detemine whether we have a term
    text = command["text"]
    text = text.split(":", maxsplit=1)
    term = text[0].strip()

    # check whether the term we ened up with isn't just an empty string
    if term:
        try:
            if len(text) == 2:
                # the split resulted in the list `text` having two items, so this is a request to set a definition
                definition = text[1].strip()
                if definition:
                    ack()
                    terms[term] = {
                        "definition": definition,
                        "added_by": command["user_name"],
                        "added_on": dt.now().strftime("%Y-%m-%d %H:%M:%S"),
                    }
                    with open("data/terms.json", mode="w", encoding="utf-8") as write_file:
                        json.dump(terms, write_file, indent=2)
                    respond(f'*{term}* is now defined as "{definition}"', response_type="ephemeral")
                else:
                    ack("Please specify a definition after the colon.")
            else:
                # the split resulted in the list `text` having only one item, so this is a request to output a definition
                ack()

                # TODO: MATCH TERMS CASE INSENSITIVELY

                if term_dict := terms.get(term):
                    # definition exists, so spit it out publicly
                    respond(
                        f"Someone asked what *{term}* means. It means: *{term_dict['definition']}*", response_type="in_channel"
                    )
                else:
                    # definition doesn't exist, let the requester know that privately
                    respond(f"*{term}* not found. Use `/define {term}: <definition>` to add it.", response_type="ephemeral")
        except Exception as e:
            logger.error(e)
    else:
        ack("You must specify a term.")
