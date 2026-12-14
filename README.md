# FlightCal

FlightCal is a Flask web app that converts a flight number and date into an iCal event, making it easy to add flight details to your calendar.

You can find it here: https://flightcal.mschm.id/

## Features

- Convert flight number and date to calendar events
- Supports iCal format (Google Calendar coming soon)
- User-friendly interface

## Deploying to Vercel

1. Push this repository to GitHub, then import it as a new project in Vercel.
2. Use the **Flask** framework preset and the repository root. Leave build and
   output settings at their defaults; no Gunicorn start command is needed.
3. Add a `SECRET_KEY` environment variable for Production and Preview. Generate
   a random value locally with `uv run python -c "import secrets; print(secrets.token_hex(32))"`.
   Keep it private and stable across deployments so flight-selection sessions
   remain valid across serverless instances. Startup fails on Vercel if it is missing.
4. Deploy, then test flight lookup, flight selection, and the downloaded `.ics`
   file on the Vercel URL. Python 3.13 is selected by `.python-version`.
5. Only after verification, add `flightcal.mschm.id` in Vercel's project domain
   settings and update its DNS using the values Vercel provides. Keep Render
   available until the domain works on Vercel.

Flightradar24 may also reject requests from Vercel with HTTP 403. Changing hosts
does not guarantee automatic lookup will work; verify it before moving the domain.

## Contributing

Contributions are welcome! Please fork the repository and create a pull request.

## License

This project is licensed under the MIT License.

## Contact

For any questions or suggestions, please contact [me@mschm.id].
