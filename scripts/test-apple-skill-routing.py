"""Exercise the message-based routing boundaries of the native Apple app skills."""
import re
import subprocess
import tomllib
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1] / "agents"


class AppleSkillRouting(unittest.TestCase):
    def test_roles_and_skill_scoped_tools(self):
        """Follow the declared handoff and resolve the real base manifests, not fixtures."""
        tap = ROOT.parent
        assistant = (ROOT / "assistant/default.toml").read_text()
        developer = (ROOT / "developer/default.toml").read_text()
        self.assertRegex(assistant, r"(?m)^# Uses: \*$")
        uses = re.search(r"(?m)^# Uses: (.*)$", developer)[1].split(", ")
        self.assertIn("designer", uses)
        fetch_tools = tomllib.loads((tap / "capabilities/webfetch/default.toml").read_text())["roles"]["mcp"]["allowed_tools"]
        swift_deps = tomllib.loads((tap / "capabilities/programming-swift/default.toml").read_text())["deps"]["require"]
        self.assertTrue(fetch_tools)
        self.assertTrue(swift_deps)
        skills_by_role = {
            "developer": ["programming-ios", "programming-osx", "programming-swift", "programming-swiftui"],
            "designer": ["design-apple-apps"],
        }
        for role, skills in skills_by_role.items():
            manifest = tomllib.loads((ROOT / role / "default.toml").read_text())
            self.assertIn("webfetch", manifest["capabilities"])
            self.assertNotIn("programming-swift", manifest["capabilities"])
            resolved = tomllib.loads(subprocess.check_output([tap / "bin/load", role], text=True))
            self.assertTrue(set(fetch_tools) <= set(resolved["roles"][0]["mcp"]["allowed_tools"]))
            self.assertTrue(set(swift_deps).isdisjoint(resolved["deps"]["require"]))
            for skill in skills:
                front = (ROOT / role / "skills" / skill / "SKILL.md").read_text().split("---", 2)[1]
                self.assertNotRegex(front, r"(?m)^domains:")
                caps = re.search(r"(?m)^capabilities: (.+)$", front)
                self.assertEqual("programming-swift" in (caps[1].split() if caps else []), role == "developer")

    def test_native_app_intents(self):
        skills = {
            "ios": ROOT / "developer/skills/programming-ios",
            "swift": ROOT / "developer/skills/programming-swift",
            "mac": ROOT / "developer/skills/programming-osx",
            "ui": ROOT / "developer/skills/programming-swiftui",
            "ux": ROOT / "designer/skills/design-apple-apps",
        }
        cases = [
            ("Build a native app for iOS", {"ios"}),
            ("Debug our iPad app after rotating mid-edit", {"ios"}),
            ("Bridge UIKit and SwiftUI views", {"ios"}),
            ("Profile an iPhone screen that stutters when scrolling", {"ios"}),
            ("Build a menu bar app for macOS", {"mac"}),
            ("Fix the focused document in our Mac desktop app", {"mac"}),
            ("Debug AppKit window restoration", {"mac"}),
            ("Review an iOS app and a macOS app side by side", {"ios", "mac", "ux"}),
            ("Review a macOS app and an iOS app side by side", {"ios", "mac", "ux"}),
            ("Review the code in our iOS app", {"ios", "ux"}),
            ("Review the code in our macOS app", {"mac", "ux"}),
            ("Review implementation of an iOS app", {"ios", "ux"}),
            ("Review an implementation for a macOS app", {"mac", "ux"}),
            ("Adapt the iPad layout for smaller windows", {"ux"}),
            ("Critique the Mac toolbar with Apple HIG", {"ux"}),
            ("iPhone navigation design review", {"ux"}),
            ("Design a native app for iPhone", {"ux"}),
            ("Adapt our document toolbar for macOS", {"ux"}),
            ("Design a native iOS app for capturing notes", {"ux"}),
            ("Set up a macOS runner to build a Rust CLI", set()),
            ("Compare Swift on Linux and Go", {"swift"}),
            ("Implement a Swift function", {"swift"}),
            ("Build an iOS app in Swift", {"ios", "swift"}),
            ("Review a macOS app using Swift", {"mac", "ux", "swift"}),
            ("Taylor Swift concert poster", set()),
            ("We need a swift response", set()),
            ("Review the iPhone advertising campaign", set()),
            ("Redesign the desktop website at mobile breakpoints", set()),
            ("Product brief: Mac owners and iPhone users", set()),
            ("Fix the build", set()),
            ("Build a native iOS and macOS app", {"ios", "mac"}),
            ("Build a native macOS/iOS app", {"ios", "mac"}),
            ("Build an app for iOS and macOS", {"ios", "mac"}),
            ("Build an app for macOS and iPadOS", {"ios", "mac"}),
            ("Build a SwiftUI app for iOS and macOS", {"ios", "mac", "ui"}),
            ("Build a native SwiftUI app", {"ui"}),
            ("Build an iOS SwiftUI app", {"ios", "ui"}),
            ("Build an iOS and macOS SwiftUI app", {"ios", "mac", "ui"}),
            ("Refactor the SwiftUI app for iOS and macOS", {"ios", "mac", "ui"}),
            ("Fix the app for iOS and macOS", {"ios", "mac"}),
            ("Fix the app for macOS and iOS", {"ios", "mac"}),
            ("Build an app for iOS, iPadOS, and macOS", {"ios", "mac"}),
            ("Build an app for macOS, iPadOS, and iOS", {"ios", "mac"}),
            ("Build an app for iOS with a separate brief for macOS", {"ios"}),
            ("Fix SwiftUI navigation state", {"ui"}),
            ("Fix SwiftData migration", {"ui"}),
            ("Implement a sectioned SwiftData query", {"ui"}),
            ("Profile a SwiftUI list that hitches", {"ui"}),
            ("Fix NavigationStack path restoration", {"ui"}),
            ("Fix MainActor isolation in our loader", {"swift"}),
            ("Explain Sendable diagnostics", {"swift"}),
            ("Fix actor reentrancy when a task is cancelled", set()),
            ("Explain actor reentrancy in Orleans", set()),
            ("Explain actor isolation", set()),
            ("Explain Swift actor reentrancy", {"swift"}),
            ("Explain actor reentrancy in Swift", {"swift"}),
            ("Fix actor reentrancy when a task is cancelled.", set()),
            ("In Orleans, fix actor reentrancy when a task is cancelled.", set()),
            ("Fix actor reentrancy when a task is cancelled in Orleans", set()),
            ("Fix cancellation in Swift concurrency code", {"swift"}),
            ("Fix @concurrent isolation in our loader", {"swift"}),
            ("Fix concurrent writes in PostgreSQL", set()),
            ("Debug a concurrent Rust queue", set()),
            ("Explain TaskGroup in Python", set()),
            ("Explain TaskGroup", set()),
            ("Fix TaskGroup cancellation in Swift", {"swift"}),
            ("Review SwiftUI code for view invalidation", {"ui"}),
            ("SwiftUI previews crash after switching schemes", {"ui"}),
            ("Review a SwiftUI design brief", set()),
            ("Update the iOS SwiftUI design brief", set()),
            ("Review the design brief for an app for iOS and macOS", {"ux"}),
            ("Review SwiftUI navigation design", set()),
            ("Product brief: SwiftData migration is on the roadmap", set()),
            ("Design a native iOS and macOS app", {"ux"}),
            ("Product brief: SwiftUI and SwiftData for iOS and macOS", set()),
            ("Build the website and mention SwiftUI in the footer", set()),
            ("Fix iOS Safari CSS on our landing page", set()),
            ("Fix macOS shell completion for our Rust CLI", set()),
            ("Ship the Swift Response newsletter", set()),
        ]
        compiled = {}
        for key, directory in skills.items():
            header = (directory / "SKILL.md").read_text().split("---", 2)[1]
            rules = [line.strip() for line in header.split("rules:\n")[1].splitlines()]
            compiled[key] = []
            for line in rules:
                pattern, sep, guard = line.partition(") file(")
                if sep:
                    self.assertEqual(guard, "Package.swift)")
                    line = pattern + ")"
                self.assertTrue(line.startswith("- match(") and line.endswith(")"), line)
                regex = line[len("- match("):-1]
                # Python accepts extensions that the runtime's Rust regex rejects.
                self.assertNotRegex(regex, r"\(\?(?:[=!]|<[=!])|\\[1-9]")
                compiled[key].append((re.compile(regex), guard[:-1] if sep else None))

        def matches(prompt: str, files: frozenset[str]) -> set[str]:
            return {key for key, rules in compiled.items()
                    if any((not guard or guard in files) and regex.search(prompt)
                           for regex, guard in rules)}

        for prompt, expected in cases:
            with self.subTest(prompt=prompt):
                self.assertEqual(matches(prompt, frozenset()), expected)
        for project, prompt, expected in [
            ("Package.swift", "Fix the build", {"swift"}),
            ("Package.swift", "Implement a parser", {"swift"}),
            ("Package.swift", "Fix actor reentrancy when a task is cancelled", {"swift"}),
            ("Package.swift", "Fix actor reentrancy when a task is cancelled.", {"swift"}),
            ("Package.swift", "Explain actor isolation", {"swift"}),
            ("Package.swift", "Suggest lunch nearby", set()),
            ("Package.swift", "Product brief: SwiftUI and SwiftData", set()),
            ("Package.swift", "Fix SwiftData migration", {"ui"}),
            ("App.xcodeproj", "Fix SwiftUI navigation state", {"ui"}),
            ("App.xcodeproj", "Suggest lunch nearby", set()),
            ("Cargo.toml", "Fix the build", set()),
        ]:
            with self.subTest(prompt=prompt, project=project):
                self.assertEqual(matches(prompt, frozenset({project})), expected)


if __name__ == "__main__":
    unittest.main()
