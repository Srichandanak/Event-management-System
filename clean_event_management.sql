-- MySQL dump 10.13  Distrib 8.0.36, for Win64 (x86_64)
--
-- Host: localhost    Database: event_management
-- ------------------------------------------------------
-- Server version	8.0.36

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Current Database: `event_management`
--

CREATE DATABASE /*!32312 IF NOT EXISTS*/ `event_management` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;

USE `event_management`;

--
-- Table structure for table `customers`
--

DROP TABLE IF EXISTS `customers`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `customers` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `email` varchar(255) NOT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `address` varchar(255) DEFAULT NULL,
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  `event_id` int DEFAULT NULL,
  `user_id` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `email` (`email`),
  KEY `event_id` (`event_id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `customers_ibfk_1` FOREIGN KEY (`event_id`) REFERENCES `events` (`id`) ON DELETE SET NULL,
  CONSTRAINT `customers_ibfk_2` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB AUTO_INCREMENT=20 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `customers`
--

LOCK TABLES `customers` WRITE;
/*!40000 ALTER TABLE `customers` DISABLE KEYS */;
INSERT INTO `customers` VALUES (1,'Srichandana','23204024@rmd.ac.in',NULL,NULL,'2024-12-19 17:59:41',2,3),(2,'alkalyani123@gmail.com','alkalyani123@gmail.com',NULL,NULL,'2024-12-26 20:06:10',1,2),(4,'ramcharan1 ','alkalyani1234@gmail.com',NULL,NULL,'2024-12-27 17:51:27',9,7),(7,'pooja','sam@gmail.com',NULL,NULL,'2024-12-27 20:23:38',17,5);
/*!40000 ALTER TABLE `customers` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `events`
--

DROP TABLE IF EXISTS `events`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `events` (
  `id` int NOT NULL AUTO_INCREMENT,
  `event_name` varchar(100) NOT NULL,
  `organizer_name` varchar(100) NOT NULL,
  `address` varchar(255) NOT NULL,
  `event_description` text NOT NULL,
  `location` varchar(100) NOT NULL,
  `start_time` datetime NOT NULL,
  `end_time` datetime NOT NULL,
  `event_type` varchar(50) NOT NULL,
  `hall` varchar(255) DEFAULT NULL,
  `status` enum('Pending','Confirmed','Cancelled') DEFAULT 'Pending',
  `user_id` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `events_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE SET NULL
) ENGINE=InnoDB AUTO_INCREMENT=18 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `events`
--

LOCK TABLES `events` WRITE;
/*!40000 ALTER TABLE `events` DISABLE KEYS */;
INSERT INTO `events` VALUES (1,'Kalyani\'s Birthday party','Kalyani','vishakapatnam','A Birthday party','vishakapatnam','2024-12-13 00:00:00','2024-12-14 00:00:00','Birth Day',NULL,'Confirmed',NULL),(2,'Srichandana\'s Birthday party','Srichandana','vishakapatnam','abcd','vishakapatnam','2024-12-24 17:59:00','2024-12-25 17:59:00','Birth Day',NULL,'Pending',NULL),(3,'Ramcharan\'s Birthday party','ramcharan K','vishakapatnam','A Big Birthday Partyy','vishakapatnam','2024-07-10 20:05:00','2024-07-11 20:05:00','Birth Day',NULL,'Confirmed',NULL),(4,'Ramcharan\'s Birthday party','ramcharan K','vishakapatnam','jadgsbd f','vishakapatnam','0678-05-31 12:12:00','7890-06-05 12:12:00','Wedding',NULL,'Pending',NULL),(5,'Ramcharan\'s Birthday party','ramcharan K','vishakapatnam','asdfg','vishakapatnam','2024-03-12 03:56:00','2024-03-12 09:00:00','Ceremony',NULL,'Pending',NULL),(6,'Ramcharan\'s Birthday party','ramcharan K','vishakapatnam','asdfghjk','vishakapatnam','2004-12-12 05:00:00','2004-12-13 05:00:00','Workshop',NULL,'Pending',NULL),(7,'Ramcharan\'s Birthday party','ramcharan K','vishakapatnam','asdfghjk','vishakapatnam','2004-12-12 05:00:00','2004-12-13 05:00:00','Workshop',NULL,'Pending',NULL),(8,'Ramcharan\'s Birthday party','ramcharan K','vishakapatnam','asdfghj','vishakapatnam','1212-12-12 12:12:00','2121-12-12 23:23:00','Wedding',NULL,'Pending',NULL),(9,'Ramcharan\'s Birthday party','ramcharan1','vishakapatnam','jadgsbd f','vishakapatnam','1111-11-11 11:11:00','1111-11-11 11:11:00','Workshop',NULL,'Pending',7),(10,'Sam\'s Birthday Bash','Samantha','Vishakhapatnam','A Tollywood Eve Event','R K Beach','2025-02-26 00:00:00','2025-02-26 12:00:00','Birth Day',NULL,'Pending',NULL),(11,'Sam\'s Birthday Bash','Samantha','Vishakhapatnam','a big eve','R K Beach','2022-12-12 12:01:00','2022-02-20 22:22:00','Conference',NULL,'Pending',NULL),(12,'Sam\'s Birthday Bash','Samantha','Vishakhapatnam','a big day','R K Beach','1212-12-12 12:12:00','1212-12-13 22:22:00','Birth Day',NULL,'Pending',NULL),(13,'Sam\'s Birthday Bash','Samantha','Vishakhapatnam','a big day','R K Beach','1212-12-12 12:12:00','1212-12-13 22:22:00','Birth Day',NULL,'Pending',NULL),(14,'Sam\'s Birthday Bash','Samantha','Vishakhapatnam','a big day','R K Beach','1212-12-12 12:12:00','1212-12-13 22:22:00','Birth Day',NULL,'Pending',NULL),(15,'Ramcharan\'s Birthday party','ramcharan K','vishakapatnam','asdfghjk','vishakapatnam','2345-03-12 12:34:00','5677-04-23 11:56:00','Ceremony',NULL,'Pending',NULL),(16,'Ramcharan\'s Birthday party','ramcharan K','vishakapatnam','asdfghjk','vishakapatnam','5679-03-12 09:59:00','6789-03-12 05:59:00','Birth Day',NULL,'Pending',NULL),(17,'Ramcharan\'s Birthday party','ramcharan K','vishakapatnam','asdfghjk','vishakapatnam','5679-03-12 09:59:00','6789-03-12 05:59:00','Birth Day',NULL,'Pending',NULL);
/*!40000 ALTER TABLE `events` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `halls`
--

DROP TABLE IF EXISTS `halls`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `halls` (
  `id` int NOT NULL AUTO_INCREMENT,
  `hall` varchar(100) NOT NULL,
  `attendees` int NOT NULL,
  `food` enum('vegetarian','non_vegetarian','both') NOT NULL,
  `tech` varchar(255) DEFAULT NULL,
  `setup` varchar(255) DEFAULT NULL,
  `av` varchar(255) DEFAULT NULL,
  `parking` varchar(100) DEFAULT NULL,
  `artistic` text,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `halls`
--

LOCK TABLES `halls` WRITE;
/*!40000 ALTER TABLE `halls` DISABLE KEYS */;
INSERT INTO `halls` VALUES (1,'grand_ballroom',200,'vegetarian','projector','stage','led_screen','valet','no','2024-12-20 16:50:03'),(2,'artistic_studio',20,'vegetarian','microphone','lighting,decor','live_stream',NULL,'No need','2024-12-26 14:37:10'),(3,'artistic_studio',20,'vegetarian','projector','stage','led_screen','valet','lakdj','2024-12-27 12:15:55'),(4,'grand_ballroom',200,'both','projector,microphone,speaker_system','stage,lighting,decor','led_screen,live_stream','valet','Cool and elegant','2024-12-27 15:43:32');
/*!40000 ALTER TABLE `halls` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `notifications`
--

DROP TABLE IF EXISTS `notifications`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `notifications` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `event_id` int NOT NULL,
  `message` text NOT NULL,
  `is_read` tinyint(1) DEFAULT '0',
  `acknowledged` tinyint(1) DEFAULT '0',
  `timestamp` datetime DEFAULT CURRENT_TIMESTAMP,
  `notification_type` enum('Event Update','Ticket Purchase','Reminder','Cancellation') DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  KEY `event_id` (`event_id`),
  CONSTRAINT `notifications_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  CONSTRAINT `notifications_ibfk_2` FOREIGN KEY (`event_id`) REFERENCES `events` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `notifications`
--

LOCK TABLES `notifications` WRITE;
/*!40000 ALTER TABLE `notifications` DISABLE KEYS */;
INSERT INTO `notifications` VALUES (1,2,1,'Dear kalyani ,I kindly request you to contact 910127347486 by 5:00 PM tomorrow to discuss regarding Kalyani\'s Birthday party.Thank you for your co-operation!',0,0,'2024-12-13 19:21:18',NULL),(2,2,1,'Dear Kalyani ,I kindly request you to contact 910127347486 by 5:00 PM tomorrow to discuss regarding Kalyani\'s Birthday party.Thank you for your co-operation!',0,0,'2024-12-16 19:24:22',NULL),(3,2,1,'Dear Kalyani ,I kindly request you to contact 910127347486 by 5:00 PM tomorrow to discuss regarding Kalyani\'s Birthday party.Thank you for your co-operation!',0,0,'2024-12-18 21:37:15',NULL),(4,2,1,'Dear Kalyani ,I kindly request you to contact 910127347486 by 5:00 PM tomorrow to discuss regarding Kalyani\'s Birthday party.Thank you for your co-operation!',0,0,'2024-12-19 22:28:03',NULL),(5,2,1,'Dear Kalyani ,I kindly request you to contact 910127347486 by 5:00 PM tomorrow to discuss regarding Kalyani\'s Birthday party.Thank you for your co-operation!',0,0,'2024-12-19 22:39:01',NULL),(6,5,3,'Dear ramcharan K ,I kindly request you to contact 1234567891 by 5:00 PM tomorrow to discuss regarding Ramcharan\'s Birthday party.Thank you for your co-operation!',0,0,'2024-12-26 20:13:17',NULL),(7,3,2,'qwtyjk',0,0,'2024-12-27 20:10:38',NULL),(8,5,17,'hey pooja1',0,0,'2024-12-27 21:58:25',NULL);
/*!40000 ALTER TABLE `notifications` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `tickets`
--

DROP TABLE IF EXISTS `tickets`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `tickets` (
  `id` int NOT NULL AUTO_INCREMENT,
  `ticket_name` varchar(100) NOT NULL,
  `quantity` int NOT NULL,
  `event_id` int DEFAULT NULL,
  `event_type` varchar(255) NOT NULL,
  `customer_name` varchar(100) DEFAULT NULL,
  `ticket_class` enum('1','2','3') NOT NULL,
  `bank_name` varchar(50) DEFAULT NULL,
  `card_type` enum('credit','debit') DEFAULT NULL,
  `cvv_number` varchar(4) DEFAULT NULL,
  `customer_id` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `event_id` (`event_id`),
  CONSTRAINT `tickets_ibfk_1` FOREIGN KEY (`event_id`) REFERENCES `events` (`id`) ON DELETE CASCADE,
  CONSTRAINT `tickets_chk_1` CHECK ((`quantity` >= 0))
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `tickets`
--

LOCK TABLES `tickets` WRITE;
/*!40000 ALTER TABLE `tickets` DISABLE KEYS */;
INSERT INTO `tickets` VALUES (1,'Kalyani\'s Birthday Party',5,NULL,'Birthday','ANJALI','1','icici','credit','345',NULL),(2,'Srichandana birthday',100,NULL,'Birthday','ANJALI','1','sbi','credit','345',NULL),(3,'Sam\'s BB',200,NULL,'Big Size','KONDAPATURI SRICHANDANA','1','canara','credit','345',NULL),(4,'Sam\'s BB',200,NULL,'Big Size','KONDAPATURI SRICHANDANA','1','icici','credit','345',NULL),(5,'Srichandana birthday',100,NULL,'party','KONDAPATURI SRICHANDANA','3','icici','credit','345',NULL);
/*!40000 ALTER TABLE `tickets` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(50) NOT NULL,
  `password` varchar(255) DEFAULT NULL,
  `mobile` varchar(15) DEFAULT NULL,
  `dob` date DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `city` varchar(50) DEFAULT NULL,
  `state` varchar(50) DEFAULT NULL,
  `role` enum('admin','user') DEFAULT 'user',
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`),
  KEY `idx_users_email` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=14 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'admin','admin','07842597100','2005-12-24','23204024@rmd.ac.in','Bangalore','Karnataka','admin'),(2,'kalyani','srilu','07842597100','2005-12-14','srichandanak.24@gmail.com','Vishakapatnam','Andhra Pradesh','user'),(3,'Srichandana','admin','9951219100','2005-12-24','23204024@rmd.ac.in','Bangalore','Karnataka','user'),(5,'ramcharan K','ram/123@','9951219100','2011-07-10','alkalyani123@gmail.com','hyderabad','Telangana','user'),(6,'ramcharan ','1@','9951219100','1212-12-12','alkalyani123@gmail.com','hyderabad','Telangana','user'),(7,'ramcharan1 ','1@','9951219100','1212-12-12','alkalyani1234@gmail.com','hyderabad','Telangana','user'),(8,'Samantha','sam@1','9951219100','2000-12-28','sam@gmail.com','hyderabad','Telangana','user'),(9,'pooja','pooja','1234567890','3456-03-12','sam@gmail.com','hyderabad','Telangana','user'),(10,'pooja1','123456','1234567890','2024-12-11','sam@gmail.com','hyderabad','Telangana','user'),(11,'pooja12','1234578','1234567890','2024-12-13','sam@gmail.com','hyderabad','Telangana','user'),(12,'pooja12000','yuihr5','345','1212-12-12','sam@gmail.com','hyderabad','Telangana','user'),(13,'hindhuja','12345678','9025451807','2005-07-07','hindhujar2005@gmail.com','Chennai','TamilNadu','user');
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-03-10 21:21:16
