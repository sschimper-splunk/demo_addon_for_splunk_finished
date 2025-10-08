# demo_addon_for_splunk_finished
Example of a Splunk Add-on developed with the [UCC Framework](https://splunk.github.io/addonfactory-ucc-generator/).

It contains two modular inputs, onboarding data from the [National Grid Carbon Intensity API](https://carbon-intensity.github.io/api-definitions/#get-intensity)

To build the Add-on, run:
`ucc-gen build --ta-version=1.0.0`

The resulting add-on will appear in the `output` folder and can be packaged for Splunk via:
`ucc-gen package --path output/demo_addon_for_splunk_finished`.

Documentation on the UCC Framework can be found here: [https://splunk.github.io/addonfactory-ucc-generator/](https://splunk.github.io/addonfactory-ucc-generator/).