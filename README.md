# Social Media Links (mod_social_media_links)

Joomla module to display social media links with inline SVG icons.

**Version:** 1.0.3  
**Author:** mamphis  
**Created:** 2026-03-26

**Description:** Renders configured social media URLs (Instagram, Facebook, Twitter, LinkedIn, YouTube) as linked SVG icons. Module parameters are defined in the module XML and rendered by a small dispatcher.

**Installation**
- Copy the `mod_social_media_links` folder into your Joomla `modules/` directory, or install via Joomla's extension installer using the packaged zip.
- Ensure the following folders are present: `services`, `src`, `language`, and `media`.

**Configuration**
- The module exposes the following URL parameters (set in the module settings): `instagram`, `facebook`, `twitter`, `linkedin`, `youtube`.
- Open the module's configuration in the Joomla admin and paste the full URLs for each service you want to show.

![Module configuration screenshot](./docs/configuration.png)

**Usage**
- The module outputs a container with class `sml-links` containing one `.sml-link` per configured service. Each link opens in a new tab and uses an inline SVG icon.
- The CSS is provided in the module media and is registered via Joomla's WebAssetManager.

**Files of interest**
- [mod_social_media_links.xml](mod_social_media_links.xml#L1) — module metadata and parameter definitions
- [services/provider.php](services/provider.php#L1) — DI service provider registering the module dispatcher
- [src/Dispatcher/Dispatcher.php](src/Dispatcher/Dispatcher.php#L1) — renders the links and loads assets
- [src/Helper/LogoHelper.php](src/Helper/LogoHelper.php#L1) — inline SVG icons for each social network
- [media/css/main.css](media/css/main.css#L1) — basic styling for the icons
- [scripts/build.py](scripts/build.py#L1) — helper script to create a zip package of the module

**Development / Packaging**
- To create a zip of the module for installation, run the build script from the repository root:

```bash
python3 scripts/build.py
```

The script respects patterns in a `.buildignore` file if present.

**Notes**
- The module namespace is `Mamphis\Module\SML` as declared in the XML.  
- Icons are SVG and styled to fit a 48×48 container by default.

If you'd like, I can: package the module now, add a `.buildignore`, or add installation instructions for Joomla's Extension Manager.
