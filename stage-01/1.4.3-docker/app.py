# Topic: 1.4.3 Docker (the app that runs inside the container)
# Use case: same app runs the same way on your laptop, a server or the cloud
import os
import sys

name = os.environ.get("NAME", "world")  # value comes from: docker run -e NAME=Ravi
print(f"Hello {name} from Python {sys.version_info.major}.{sys.version_info.minor} inside the container")
