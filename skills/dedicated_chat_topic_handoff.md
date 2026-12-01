# Dedicated Chat Topic Handoff

## Activation scope

- **YES:** when the user orders a topic moved or passed to its dedicated chat, or that chat created. **NO:** for moving files between folders or reordering messages inside one chat: «move» here is between chats, with a visible acta deposited.

## Build the acta

- Before moving anything, identify the destination chat from the standing record of dedicated chats; create it first when the user ordered a new one that does not exist yet.
- Compile one consolidated acta covering the topic's decisions, current state, pending items, key files and links, and applicable rules.
- Write the acta from the topic's current record, not from a summary of the conversation you happen to be in.

## Deposit it as visible messages

- Send the acta as visible messages inside the destination chat, in order, so opening that chat shows the full topic history as readable content.
- Never treat forked or inherited internal context as a completed move: it travels invisibly and the destination chat looks empty to the user.
- Split a long acta into numbered visible messages rather than shrinking it, so no decision or pending item is dropped.

## What "move" means to Sergio (2026-11-13)

- Sergio's definition of «mover/pasar» is literal: put it in the destination AND stop holding it at the origin — never a copy that leaves the topic alive in two chats. Individual messages cannot be deleted or relocated, so never claim an erasure that did not happen; state plainly that the origin keeps only its conversation history and from that moment the topic is worked, reported and opened ONLY in the destination chat.
- A deposit sent with `chat.send_message` arrives as an internal handoff note the user may not see as a normal message. The move counts as visible only when the destination chat's own agent re-posts the key content (links, state, pending items) as its own ordinary assistant messages. Verify THAT, and prefer the user's own "ya lo veo" over any server-side read-back before reporting the move done.

## Verify before reporting

- Read the destination chat back and confirm the acta messages are present and readable before reporting the move done.
- When the read-back cannot confirm visibility, report the move as not completed and deposit the acta again; never claim success and let the user discover the empty chat.
- Leave only a short pointer in the origin chat naming the destination chat and stating the acta is deposited there; work and confirmations stay in the chat that owns the topic.

## Alternatives for better results

- Link project files and deliverables from the acta instead of copying large documents into the chat: the destination stays readable and points at the single current version.
- When the topic changes after the move, add a dated addendum message to the destination chat rather than editing the original acta, so the sequence of decisions stays visible.
