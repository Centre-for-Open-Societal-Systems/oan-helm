# Agristack

Farmer, Crop Sown and Livestock Registry on Open Agri Stack 1.0.0 (branch `develop_agristack` of the three registry repositories), on their own server. Everything is in the namespace `agristack`, with one Commons. All host names are directly under `agristack.oanstaging.com`.

| Release | Chart | Values | Installed by |
|---|---|---|---|
| `commons` | openg2p-commons-base 2.4.1 | `values/commons-base.yaml` | administrator |
| `commons-services` | openg2p-commons-services 2.4.1 | `values/commons-services.yaml` | administrator |
| `farmer-registry` | openg2p-farmer-registry, `-agristack` version | `values/farmer.yaml` | Jenkins |
| `livestock-registry` | openg2p-livestock-registry, `-agristack` version | `values/livestock.yaml` | Jenkins |
| `cropsown-registry` | openg2p-cropsown-registry, `-agristack` version | `values/cropsown.yaml` | Jenkins |
| `commons-partners` | `addons/commons-partners` | `values/commons-partners.yaml` | administrator |

The order in the table is the install order. Farmer comes before the other two because they need its public signing key. Install `commons-partners` after the three registries so Partner Management can read Farmer's data-scope catalogue. The registry charts already name the images of their build, so the values name none.

## Before the install

- The server can pull from our image store, a wildcard certificate and DNS exist for `*.agristack.oanstaging.com`, and Istio has a gateway for these names.
- Placeholders are replaced in a copy outside git: `ADMIN_EMAIL` in `commons-base.yaml`; `IMAGE_HOST` in `commons-services.yaml`.
- These Secrets are made by hand and never kept in git:

| Secret | Keys | Before |
|---|---|---|
| `consent-manager-signing` | `cm_signing.p12`, `password` | `commons-services` |
| `livestock-farmer-lookup-signing-ed25519` | `private-key.pem` | `livestock-registry` |
| `livestock-farmer-source-key` | `source-public-key.pem` | `livestock-registry` |
| `crop-farmer-lookup-signing-ed25519` | `private-key.pem` | `cropsown-registry` |
| `crop-farmer-source-key` | `source-public-key.pem` | `cropsown-registry` |

## Master Data

The geography with kebeles and our own lists are in the pack `ETH-OAN`, which only our image `eoan/openg2p-data/master-data-db-seed` has. It is loaded into an empty Master Data once, with `masterData.geoSeed.load.geo` and `load.codelists` set to `true` for that install. This is done, so both are `false`: loading a geography again fails on the levels that exist and stops the upgrade, and loading the lists again opens drafts wherever a list was changed in Master Data. Load new data on purpose, with the setting for that one upgrade. Keep `masterData.geoSeed.enabled` on; the job also sets up the approval rules.

The screens and the API are our own images, built from the branch `develop_agristack` of the repository `mds`: OpenG2P 1.2.0 with our additions. To go back to the plain images, stop the Master Data API, run `deploy/sql/remove-coss-extension.sql` from that repository on the database `master_data`, and install without the two image entries.

## Upgrading Commons

The charts keep the passwords they made: on an upgrade they read them from the Secrets in the namespace. The account that runs Helm must therefore be able to read those Secrets. If Helm still says that a password must not be empty, pass the present value from the Secret named in the message, and never a new one.

## Jenkins

`rbac/registry-deployer-rbac.yaml` makes the identity Jenkins uses, with rights in this namespace only. The file says how to apply it and how to make the kubeconfig for the credential `agristack-kubeconfig`.

## Install partners

After Farmer, Livestock and Crop are installed, run:

```sh
helm upgrade --install commons-partners addons/commons-partners -n agristack --reset-values -f environments/agristack/values/commons-partners.yaml --atomic --wait
```

It registers the public keys of the senders and what Crop and Livestock may read from Farmer. It can run again and finishes only its own exact pending onboarding or policy request. A policy that this job wrote itself is replaced when the values change, and the log shows declared changes and fields reset to defaults. A policy that somebody else changed stops it, unless the partner has `allowPolicyReplacement: true`; a revoked policy remains withdrawn for a partner manager to decide.

## After the install

- For the farmer look-up in the Crop web form, make a Farmer role with only `register:view` in IAM and give it to the Crop users who need it.
