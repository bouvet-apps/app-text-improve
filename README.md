# Text improvement app for Enonic XP

This Enonic XP application adds a widget to your [Enonic XP](https://github.com/enonic/xp) site. This widget lets you use ChatGPT to run a simple usertest on your text content.

__NB! The app requires paid OpenAI subscription__

## Installation
### Build yourself
Build this app with gradle. In the terminal, from the root of the project, enter `./gradlew build`.
On Windows, just enter `gradlew build` in the command line from the project root.
Next, move the JAR file from /build/libs to your `$XP_HOME/deploy` directory.

The **Text improve** app will then be available in the widget panel in the content studio.

If you update package.json, make sure to run `./gradlew npm_install`.

## How to use this app
After adding this app you should see a new Textimprove option in the detail panel to the top right in the content studio.

### Adding API key
The app is dependent on an openai API key to communicate with the ChatGPT api.
Follow the steps below to create and add the API key to the widget:
- Go to the [openai webpage](https://openai.com/)
- Click "log in" to create a free account
- Select API
- Hover over the openai icon to the left to open the usermenu
- Select API keys and create a new key
- Create a config file called `no.bouvet.app.textimprove.cfg`
- Copy the key and add it to the file like so: `apiKey = <YOUR KEY>`
- The AI model that is currently in use is `gpt-6-luna`. If you want to use another model from OpenAI, add `model = <MODEL NAME>` to the config
- Store the config file on the Enonic server

If the server is hosted by Enonic, then they have to add the config file to the server.

### Checking reader expectations
Selecting a content and pressing the **Check reader expectations** button will start the process.
The widget will send the title and preface of the article to ChatGPT and ask for a reader's expectations.
The answer will be displayed in the widget.

### Validating reader expectations
Selecting a content and pressing the **Validate reader expectations** button will start the process.
The widget will send the entire article to ChatGPT and ask if the article fulfills the reader's expectations, based on the title and preface.
The answer will be displayed in the widget.

## Releases and Compatibility

| Version | XP version |
|---------| ------------- |
| 1.1.0   | >=7.14.4 |
| 1.0.2   | >=7.9.2 |
| 1.0.1   | >=7.9.2 |

### Publishing a release

A push of a `MAJOR.MINOR.PATCH` tag builds the app and creates a GitHub Release
with the JAR attached. The tagged commit must be in `main`'s history and the
tag must match `version` in `gradle.properties`. The release workflow then
publishes that JAR, its POM and Maven metadata to the public
[`bouvet-apps/maven`](https://github.com/bouvet-apps/maven) repository.

To publish an existing GitHub Release, run **Publish to public Maven
repository** from the Actions tab and enter its version. The workflow must exist
on the default branch before it can be run manually. It uses the release's JAR
and generates metadata from the matching tagged source.

The public JAR URL is:

```
https://github.com/bouvet-apps/maven/raw/main/com/github/bouvet-apps/app-text-improve/<version>/app-text-improve-<version>.jar
```

For automatic publishing, initialize `bouvet-apps/maven` with a `main` branch.
Install a GitHub App on that repository with Contents read and write permission,
and allow it to push to `main`. Configure `MAVEN_PUBLISHER_CLIENT_ID` as an
Actions variable and `MAVEN_PUBLISHER_PRIVATE_KEY` as an Actions secret in this
repository. Do not put the private key in source control.

The workflow refuses to replace an existing version. Older releases can be
published later; Maven metadata keeps the highest numeric version as latest.
If another publication changes the Maven repository during a run, the push can
fail; rerun the failed job so it checks out the latest state. If Maven
publication fails after the GitHub Release is created, rerun the Maven job or
run the Maven workflow manually for that version.


## Changelog
### Version 1.1.0
* Upgraded Enonic XP dependency from 7.9.2 to 7.14.4
* Upgraded Gradle wrapper from 8.3 to 8.11.1 and updated Gradle plugins
* Minor dependency updates
* Removed unused `org.ajoberstar.grgit` Gradle plugin
* Info panel text in the widget is now fully localised (English and Norwegian) via i18n keys
* Fixed typo in Norwegian translation
* Updated AI model from `gpt-3.5-turbo` to `gpt-6-luna`
* Added ability to change model
* Updated the UI
* Removed the ability to run both prompts at once

### Version 1.0.2
* Updated readme to specify that the app requires paid OpenAI subscription
* Bumped webpack, braces and micromatch to fix dependabot alerts

### Version 1.0.1
* Initial release
