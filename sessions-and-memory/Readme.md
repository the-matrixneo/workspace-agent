| Term      | Meaning/Role                                             |
| --------- | -------------------------------------------------------- |
| Session   | Holds state + event history per chat                     |
| State     | Mutable context for each session (dict of keys/values)   |
| Events    | List of messages, tool calls, responses in a session     |
| Runner    | Controller combining agents and sessions for interaction |
| In-Memory | Fast, non-persistent session storage                     |
| Database  | Persistent storage for sessions and state                |
| Vertex AI | Cloud-based memory/session storage                       |
