# Upload guide — keep every file at repository root

Your GitHub profile repository is:

`https://github.com/Purushotham9010/Purushotham9010`

The final structure must be:

```text
Purushotham9010/
├── README.md
├── profile-status.json
├── assets/
│   ├── control-room-banner.png
│   └── impact-strip.svg
├── scripts/
│   └── update_profile.py
└── .github/
    └── workflows/
        └── update-profile.yml
```

Do not upload the outer `Purushotham9010_Profile_Control_Room` folder into the repository. Upload its contents.

## Recommended method: Git commands

```bash
git clone https://github.com/Purushotham9010/Purushotham9010.git
cd Purushotham9010
```

Copy the package contents into this cloned folder, replacing the old root `README.md`. Then run:

```bash
git add README.md profile-status.json assets scripts .github
git commit -m "Redesign profile as a DevOps control room"
git push origin main
```

## GitHub website method

1. Open the profile repository.
2. Replace the root `README.md` with the new `README.md`.
3. Upload `profile-status.json` at the root.
4. Upload `assets/control-room-banner.png` and `assets/impact-strip.svg` under the root `assets` directory.
5. Upload `scripts/update_profile.py` under the root `scripts` directory.
6. Upload `.github/workflows/update-profile.yml` under `.github/workflows`.
7. Commit all changes to `main`.
8. Open the Actions tab and run **Update profile pulse** once.

## Updating the live status later

Edit only `profile-status.json` and commit it. The GitHub Actions workflow will regenerate the status table in `README.md`.
