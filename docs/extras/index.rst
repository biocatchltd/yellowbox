.. module:: extras
    :synopsis: Implementation of external services.

.. _extras:

Yellowbox Extras
=======================================

These services are in their own packages. Installing the extra (``pip install yellowbox[redis]``) installs the package.

The packages require Python 3.14 or later, except for ``yellowbox-kraft``. On older versions, the other extras install
nothing.

.. list-table::
    :header-rows: 1

    * - Extra
      - Package
      - Import from
      - Before 0.12
    * - ``aerospike``
      - `yellowbox-aerospike <https://pypi.org/project/yellowbox-aerospike/>`_
      - ``yellowbox_aerospike``
      - ``yellowbox.extras.aerospike``
    * - ``azure``
      - `yellowbox-azurite <https://pypi.org/project/yellowbox-azurite/>`_
      - ``yellowbox_azurite``
      - ``yellowbox.extras.azure_storage``
    * - ``gcs``
      - `yellowbox-fake-gcs <https://pypi.org/project/yellowbox-fake-gcs/>`_
      - ``yellowbox_fake_gcs``
      - ``yellowbox.extras.fake_gcs``
    * - ``kafka``
      - `yellowbox-kraft <https://pypi.org/project/yellowbox-kraft/>`_
      - ``yellowbox_kraft``
      - ``yellowbox.extras.kafka``
    * - ``logstash``
      - `yellowbox-logstash <https://pypi.org/project/yellowbox-logstash/>`_
      - ``yellowbox_logstash``
      - ``yellowbox.extras.logstash``
    * - ``mssql``
      - `yellowbox-mssql <https://pypi.org/project/yellowbox-mssql/>`_
      - ``yellowbox_mssql``
      - ``yellowbox.extras.mssql``
    * - ``postgresql``
      - `yellowbox-postgresql <https://pypi.org/project/yellowbox-postgresql/>`_
      - ``yellowbox_postgresql``
      - ``yellowbox.extras.postgresql``
    * - ``rabbit``
      - `yellowbox-rabbitmq <https://pypi.org/project/yellowbox-rabbitmq/>`_
      - ``yellowbox_rabbitmq``
      - ``yellowbox.extras.rabbit_mq``
    * - ``redis``
      - `yellowbox-redis <https://pypi.org/project/yellowbox-redis/>`_
      - ``yellowbox_redis``
      - ``yellowbox.extras.redis``
    * - ``vault``
      - `yellowbox-vault <https://pypi.org/project/yellowbox-vault/>`_
      - ``yellowbox_vault``
      - ``yellowbox.extras.vault``
    * - ``webserver``
      - `yellowbox-webserver <https://pypi.org/project/yellowbox-webserver/>`_
      - ``yellowbox_webserver``
      - ``yellowbox.extras.webserver``

Class names are the same as before, except for Kafka: ``KafkaService`` is replaced by ``KraftService``.

These are still part of Yellowbox:

.. toctree::
    :maxdepth: 2
    :caption: Contents:
    :glob:

    *
