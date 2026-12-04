# My Aniyomi Anime Sources

Personal filtered repository for **ReAnime**, **KotoPlay**, **Miruro**, **Gotaku**, and **AniPM**.

## Important limitations

This project **does not create extensions**. It selects existing extension metadata from the Yuzono Aniyomi index. A source appears only if Yuzono already publishes a matching extension. A missing site requires an independently developed and tested Aniyomi APK. The APK download URLs continue to point to the upstream provider; they are not hosted here. The index cannot work offline.

## Publish on GitHub

1. Create a new **public** GitHub repository (e.g. `my-aniyomi-repo`). GitHub Raw URLs for private repositories require authentication and normally cannot be used directly as Aniyomi repository URLs.
2. Upload **all** the files and folders in this ZIP to the repository's `main` branch, including `.github/workflows/update.yml`.
3. In GitHub, go to **Actions → Update personal Aniyomi index → Run workflow**. If Actions cannot push, enable **Settings → Actions → General → Workflow permissions → Read and write permissions**.
4. After the workflow succeeds, open `status.json` to see which of the five sites were found. Missing sites are **not** available as working extensions through this repository.
5. In Aniyomi, add the anime extension repository URL:

   `https://raw.githubusercontent.com/YOUR_USERNAME/my-aniyomi-repo/main/index.min.json`

   Replace the username and repository name with your actual values.

The workflow runs daily to refresh the index. Existing installed extensions are still maintained by their original publisher.

## Source websites

- https://reanime.cz/home
- https://kotoplay.to
- https://www.miruro.cx
- https://gotaku.to
- https://anipm.pk

## Security

Only install APKs from publishers you trust. This project does not inspect or verify upstream APKs.
