CREATE TABLE `contatos` (
    `NomeCompleto` VARCHAR(60) NOT NULL,
    `Endereco` VARCHAR(90) DEFAULT NULL,
    `Numero` VARCHAR(25) NOT NULL,
    `Email` VARCHAR(90) DEFAULT NULL,
    PRIMARY KEY (`Numero`)
) ENGINE = InnoDB
  DEFAULT CHARSET = utf8mb4
  COLLATE = utf8mb4_0900_ai_ci;