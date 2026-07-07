# Deployment

## Recommended prototype VM

A practical starting point:

```text
2 vCPU
4 GB RAM
40–80 GB SSD
Ubuntu 24.04 LTS
Docker Engine + Compose plugin
```

The workload is mostly network I/O and database writes. Storage growth depends on the number of watched content items and snapshot frequency.

## Docker Compose

```bash
cp .env.example .env
nano .env
docker compose up -d --build
docker compose ps
docker compose logs -f trendpulse
```

## Updating

```bash
git pull
docker compose up -d --build
```

## Backup

At minimum, back up PostgreSQL before upgrades:

```bash
docker compose exec -T postgres \
  pg_dump -U trendpulse -d trendpulse > trendpulse-backup.sql
```

Restore into a clean database only after reviewing the target environment and database state.

## Production hardening checklist

- use a long unique PostgreSQL password;
- never commit `.env`;
- restrict SSH access and use keys;
- enable automatic security updates;
- configure firewall rules;
- rotate leaked API/bot credentials immediately;
- add off-VM backups;
- monitor disk usage;
- configure log rotation;
- add provider-specific rate-limit handling before increasing collection volume.
