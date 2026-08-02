-- phpMyAdmin SQL Dump
-- version 5.0.2
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Apr 29, 2023 at 06:09 AM
-- Server version: 10.4.14-MariaDB
-- PHP Version: 7.4.9

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `mlm`
--

-- --------------------------------------------------------

--
-- Table structure for table `auth_group`
--

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL,
  `name` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `auth_group_permissions`
--

CREATE TABLE `auth_group_permissions` (
  `id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `auth_permission`
--

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add cards', 1, 'add_cards'),
(2, 'Can change cards', 1, 'change_cards'),
(3, 'Can delete cards', 1, 'delete_cards'),
(4, 'Can view cards', 1, 'view_cards'),
(5, 'Can add commission payments', 2, 'add_commissionpayments'),
(6, 'Can change commission payments', 2, 'change_commissionpayments'),
(7, 'Can delete commission payments', 2, 'delete_commissionpayments'),
(8, 'Can view commission payments', 2, 'view_commissionpayments'),
(9, 'Can add commission settings', 3, 'add_commissionsettings'),
(10, 'Can change commission settings', 3, 'change_commissionsettings'),
(11, 'Can delete commission settings', 3, 'delete_commissionsettings'),
(12, 'Can view commission settings', 3, 'view_commissionsettings'),
(13, 'Can add enquiries', 4, 'add_enquiries'),
(14, 'Can change enquiries', 4, 'change_enquiries'),
(15, 'Can delete enquiries', 4, 'delete_enquiries'),
(16, 'Can view enquiries', 4, 'view_enquiries'),
(17, 'Can add incomedetails', 5, 'add_incomedetails'),
(18, 'Can change incomedetails', 5, 'change_incomedetails'),
(19, 'Can delete incomedetails', 5, 'delete_incomedetails'),
(20, 'Can view incomedetails', 5, 'view_incomedetails'),
(21, 'Can add kyc documents', 6, 'add_kycdocuments'),
(22, 'Can change kyc documents', 6, 'change_kycdocuments'),
(23, 'Can delete kyc documents', 6, 'delete_kycdocuments'),
(24, 'Can view kyc documents', 6, 'view_kycdocuments'),
(25, 'Can add login', 7, 'add_login'),
(26, 'Can change login', 7, 'change_login'),
(27, 'Can delete login', 7, 'delete_login'),
(28, 'Can view login', 7, 'view_login'),
(29, 'Can add profilecompletion', 8, 'add_profilecompletion'),
(30, 'Can change profilecompletion', 8, 'change_profilecompletion'),
(31, 'Can delete profilecompletion', 8, 'delete_profilecompletion'),
(32, 'Can view profilecompletion', 8, 'view_profilecompletion'),
(33, 'Can add registration', 9, 'add_registration'),
(34, 'Can change registration', 9, 'change_registration'),
(35, 'Can delete registration', 9, 'delete_registration'),
(36, 'Can view registration', 9, 'view_registration'),
(37, 'Can add settings', 10, 'add_settings'),
(38, 'Can change settings', 10, 'change_settings'),
(39, 'Can delete settings', 10, 'delete_settings'),
(40, 'Can view settings', 10, 'view_settings'),
(41, 'Can add subscriptionpayments', 11, 'add_subscriptionpayments'),
(42, 'Can change subscriptionpayments', 11, 'change_subscriptionpayments'),
(43, 'Can delete subscriptionpayments', 11, 'delete_subscriptionpayments'),
(44, 'Can view subscriptionpayments', 11, 'view_subscriptionpayments'),
(45, 'Can add tds', 12, 'add_tds'),
(46, 'Can change tds', 12, 'change_tds'),
(47, 'Can delete tds', 12, 'delete_tds'),
(48, 'Can view tds', 12, 'view_tds'),
(49, 'Can add transaction', 13, 'add_transaction'),
(50, 'Can change transaction', 13, 'change_transaction'),
(51, 'Can delete transaction', 13, 'delete_transaction'),
(52, 'Can view transaction', 13, 'view_transaction'),
(53, 'Can add log entry', 14, 'add_logentry'),
(54, 'Can change log entry', 14, 'change_logentry'),
(55, 'Can delete log entry', 14, 'delete_logentry'),
(56, 'Can view log entry', 14, 'view_logentry'),
(57, 'Can add permission', 15, 'add_permission'),
(58, 'Can change permission', 15, 'change_permission'),
(59, 'Can delete permission', 15, 'delete_permission'),
(60, 'Can view permission', 15, 'view_permission'),
(61, 'Can add group', 16, 'add_group'),
(62, 'Can change group', 16, 'change_group'),
(63, 'Can delete group', 16, 'delete_group'),
(64, 'Can view group', 16, 'view_group'),
(65, 'Can add user', 17, 'add_user'),
(66, 'Can change user', 17, 'change_user'),
(67, 'Can delete user', 17, 'delete_user'),
(68, 'Can view user', 17, 'view_user'),
(69, 'Can add content type', 18, 'add_contenttype'),
(70, 'Can change content type', 18, 'change_contenttype'),
(71, 'Can delete content type', 18, 'delete_contenttype'),
(72, 'Can view content type', 18, 'view_contenttype'),
(73, 'Can add session', 19, 'add_session'),
(74, 'Can change session', 19, 'change_session'),
(75, 'Can delete session', 19, 'delete_session'),
(76, 'Can view session', 19, 'view_session');

-- --------------------------------------------------------

--
-- Table structure for table `auth_user`
--

CREATE TABLE `auth_user` (
  `id` int(11) NOT NULL,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_groups`
--

CREATE TABLE `auth_user_groups` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_user_permissions`
--

CREATE TABLE `auth_user_user_permissions` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `cards`
--

CREATE TABLE `cards` (
  `id` bigint(20) UNSIGNED NOT NULL,
  `card_no` varchar(20) DEFAULT NULL,
  `cvv` varchar(20) DEFAULT NULL,
  `expiry_month` varchar(10) DEFAULT NULL,
  `expiry_year` varchar(191) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `cards`
--

INSERT INTO `cards` (`id`, `card_no`, `cvv`, `expiry_month`, `expiry_year`, `created_at`, `updated_at`) VALUES
(1, '123456', '123', '12', '2023', NULL, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `commission_payments`
--

CREATE TABLE `commission_payments` (
  `id` bigint(20) UNSIGNED NOT NULL,
  `voucher_id` bigint(20) NOT NULL,
  `pout_id` varchar(20) DEFAULT NULL,
  `fk_request_id` bigint(20) UNSIGNED DEFAULT NULL,
  `amount` varchar(10) DEFAULT NULL,
  `tds_percentage` varchar(10) DEFAULT NULL,
  `tds_amount` varchar(10) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `commission_requests`
--

CREATE TABLE `commission_requests` (
  `request_id` bigint(20) UNSIGNED NOT NULL,
  `fk_user_id` bigint(20) UNSIGNED DEFAULT NULL,
  `amount` varchar(191) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `date` varchar(191) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `remarks` varchar(191) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `status` varchar(191) COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `tds_status` varchar(200) COLLATE utf8mb4_unicode_ci NOT NULL DEFAULT 'Yes',
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `commission_requests`
--

INSERT INTO `commission_requests` (`request_id`, `fk_user_id`, `amount`, `date`, `remarks`, `status`, `tds_status`, `created_at`, `updated_at`) VALUES
(13, 12, '200', '2023-04-29', '', 'paid', '', NULL, NULL),
(15, 12, '200', '2023-04-29', 'please provide cash', 'requested', '', NULL, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `commission_settings`
--

CREATE TABLE `commission_settings` (
  `id` bigint(20) UNSIGNED NOT NULL,
  `amount` varchar(10) DEFAULT NULL,
  `status` varchar(10) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  `total` varchar(10) DEFAULT NULL,
  `reference_no` varchar(10) DEFAULT NULL,
  `date` varchar(20) DEFAULT NULL,
  `fk_wallet_id` bigint(20) UNSIGNED DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `django_admin_log`
--

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext DEFAULT NULL,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) UNSIGNED NOT NULL CHECK (`action_flag` >= 0),
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `django_content_type`
--

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(14, 'admin', 'logentry'),
(16, 'auth', 'group'),
(15, 'auth', 'permission'),
(17, 'auth', 'user'),
(18, 'contenttypes', 'contenttype'),
(1, 'mlm', 'cards'),
(2, 'mlm', 'commissionpayments'),
(3, 'mlm', 'commissionsettings'),
(4, 'mlm', 'enquiries'),
(5, 'mlm', 'incomedetails'),
(6, 'mlm', 'kycdocuments'),
(7, 'mlm', 'login'),
(8, 'mlm', 'profilecompletion'),
(9, 'mlm', 'registration'),
(10, 'mlm', 'settings'),
(11, 'mlm', 'subscriptionpayments'),
(12, 'mlm', 'tds'),
(13, 'mlm', 'transaction'),
(19, 'sessions', 'session');

-- --------------------------------------------------------

--
-- Table structure for table `django_migrations`
--

CREATE TABLE `django_migrations` (
  `id` int(11) NOT NULL,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2023-04-20 06:26:30.689990'),
(2, 'auth', '0001_initial', '2023-04-20 06:26:35.657622'),
(3, 'admin', '0001_initial', '2023-04-20 06:26:48.779520'),
(4, 'admin', '0002_logentry_remove_auto_add', '2023-04-20 06:26:51.638175'),
(5, 'admin', '0003_logentry_add_action_flag_choices', '2023-04-20 06:26:51.685087'),
(6, 'contenttypes', '0002_remove_content_type_name', '2023-04-20 06:26:52.622319'),
(7, 'auth', '0002_alter_permission_name_max_length', '2023-04-20 06:26:55.137351'),
(8, 'auth', '0003_alter_user_email_max_length', '2023-04-20 06:26:55.246742'),
(9, 'auth', '0004_alter_user_username_opts', '2023-04-20 06:26:55.293603'),
(10, 'auth', '0005_alter_user_last_login_null', '2023-04-20 06:26:56.027765'),
(11, 'auth', '0006_require_contenttypes_0002', '2023-04-20 06:26:56.059054'),
(12, 'auth', '0007_alter_validators_add_error_messages', '2023-04-20 06:26:56.105919'),
(13, 'auth', '0008_alter_user_username_max_length', '2023-04-20 06:26:56.246507'),
(14, 'auth', '0009_alter_user_last_name_max_length', '2023-04-20 06:26:56.355860'),
(15, 'auth', '0010_alter_group_name_max_length', '2023-04-20 06:26:56.558931'),
(16, 'auth', '0011_update_proxy_permissions', '2023-04-20 06:26:56.668240'),
(17, 'auth', '0012_alter_user_first_name_max_length', '2023-04-20 06:26:57.277519'),
(18, 'sessions', '0001_initial', '2023-04-20 06:26:57.652425');

-- --------------------------------------------------------

--
-- Table structure for table `django_session`
--

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('cpagc442ikrkg68md9b02zdm3iiz0cvd', 'eyJzZW1haWwiOiJhZG1pbkBnbWFpbC5jb20iLCJ1c2VydHlwZSI6ImFkbWluIn0:1pry8U:Np9UmZue_HOZc3_RhcT4eSGevF-WAuTK5xZtfIO-6_k', '2023-05-11 09:41:58.033523'),
('pab4y4nbm7jneao89p11qjb8y0nhgs6a', 'eyJzZW1haWwiOiJhZG1pbkBnbWFpbC5jb20iLCJ1c2VydHlwZSI6ImFkbWluIn0:1ppiIE:8oZvJWqIQlJIURsLE9ypU3VFYLvCkjWNvWVfusVhABI', '2023-05-05 04:22:42.137685'),
('sqkrxthhtd5q69elsgvxxmy5fxfyh6t2', 'eyJzZW1haWwiOiJhZG1pbkBnbWFpbC5jb20iLCJ1c2VydHlwZSI6ImFkbWluIn0:1prx2h:-h9HgR4FZ9Tv1V9xZSK9opIeKiSTH9jNOaufdoZRfP4', '2023-05-11 08:31:55.069149'),
('ukkjblenktqqxja8wi6ezw5j372t75ir', 'eyJzZW1haWwiOiJhZG1pbkBnbWFpbC5jb20iLCJ1c2VydHlwZSI6ImFkbWluIn0:1psEls:wB-i9_x7dnWn6mjXRtqPBHE-0809occWprqVyNJwLi4', '2023-05-12 03:27:44.900380'),
('v8xiqe8wv9x7sop96u1ycv0fis50mgl7', 'eyJzZW1haWwiOiJ2aXBpbnB1bm5uYWNrYUBnbWFpbC5jb20iLCJ1c2VydHlwZSI6ImN1c3RvbWVyIn0:1psbfF:lUS_BUgv-BRbpvSYUhkaijv-Y1oUHUFOo2ZGhlpKMyk', '2023-05-13 03:54:25.695877'),
('wbrimw6ymedrq2hdvr73wawryrmztbap', 'eyJzZW1haWwiOiJyYWp1QGdtYWlsLmNvbSIsInVzZXJ0eXBlIjoiY3VzdG9tZXIifQ:1ppOZ8:mykP9D_PFgemEedAiY2BQgROSnn8arvomX3mOR1opco', '2023-05-04 07:18:50.435929'),
('zgbswg9f0d41iwusveqyf5r0zhgsov4b', 'eyJzZW1haWwiOiJhZG1pbkBnbWFpbC5jb20iLCJ1c2VydHlwZSI6ImFkbWluIn0:1pqnnP:tmyvpiAkMgqix584cNvxPaGPaEKQ_0lJq16zemXoUUI', '2023-05-08 04:27:23.577831');

-- --------------------------------------------------------

--
-- Table structure for table `enquiries`
--

CREATE TABLE `enquiries` (
  `id` bigint(20) UNSIGNED NOT NULL,
  `name` varchar(10) DEFAULT NULL,
  `email` varchar(20) DEFAULT NULL,
  `subject` varchar(20) DEFAULT NULL,
  `message` varchar(20) DEFAULT NULL,
  `reply` varchar(20) DEFAULT NULL,
  `status` varchar(20) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `enquiries`
--

INSERT INTO `enquiries` (`id`, `name`, `email`, `subject`, `message`, `reply`, `status`, `created_at`, `updated_at`) VALUES
(1, 'test', 'vipin@gmail.com', 'tesst', 'test', NULL, NULL, NULL, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `incomedetails`
--

CREATE TABLE `incomedetails` (
  `income_id` bigint(20) UNSIGNED NOT NULL,
  `fk_acct_id` bigint(20) UNSIGNED DEFAULT NULL,
  `fk_wallet_id` bigint(20) UNSIGNED DEFAULT NULL,
  `num_of_active_node` varchar(10) DEFAULT NULL,
  `amount` varchar(10) DEFAULT NULL,
  `commission_amount` decimal(10,2) NOT NULL,
  `month` varchar(10) NOT NULL,
  `year` varchar(10) NOT NULL,
  `date` varchar(10) DEFAULT NULL,
  `remarks` varchar(20) DEFAULT NULL,
  `status` varchar(20) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `incomedetails`
--

INSERT INTO `incomedetails` (`income_id`, `fk_acct_id`, `fk_wallet_id`, `num_of_active_node`, `amount`, `commission_amount`, `month`, `year`, `date`, `remarks`, `status`, `created_at`, `updated_at`) VALUES
(8, 12, NULL, '3', '24', '8.00', '4', '2023', '2023-04-24', NULL, 'active', NULL, NULL),
(9, 18, NULL, '1', '8', '8.00', '4', '2023', '2023-04-28', NULL, 'active', NULL, NULL),
(10, 14, NULL, '2', '16', '8.00', '4', '2023', '2023-04-28', NULL, 'active', NULL, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `kyc_documents`
--

CREATE TABLE `kyc_documents` (
  `id` bigint(20) UNSIGNED NOT NULL,
  `fk_user_id` bigint(20) UNSIGNED DEFAULT NULL,
  `type` varchar(20) DEFAULT NULL,
  `Identification_number` varchar(10) DEFAULT NULL,
  `path` mediumtext DEFAULT NULL,
  `status` varchar(20) DEFAULT NULL,
  `remarks` varchar(20) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp(),
  `updated_at` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `kyc_documents`
--

INSERT INTO `kyc_documents` (`id`, `fk_user_id`, `type`, `Identification_number`, `path`, `status`, `remarks`, `created_at`, `updated_at`) VALUES
(3, 3, 'pancardno', '252212', 'pp03.pptx', '(\'inactive\',)', '', '2023-03-24 08:47:19', NULL),
(4, 3, 'aadharno', '785469', 'Enterovirus Disease Prediction using Machine Learning.pdf', 'inactive', '', '2023-03-24 08:49:33', NULL),
(5, 3, 'pancardno', '25552', 'cloud computing TB.pdf', 'inactive', '', '2023-03-24 11:02:32', NULL),
(7, 12, 'Aadhar Card', '1234234324', '600x400_0xPEcBs.jpg', 'active', NULL, '2023-04-21 03:00:25', NULL),
(8, 18, 'Aadhar Card', 'Adhar Card', 'profile_HbKC7bw.png', 'inactive', NULL, '2023-04-28 03:03:00', NULL),
(9, 18, 'Pan Card', 'Pan no', 'profile_ANtJIZs.png', 'inactive', NULL, '2023-04-28 03:03:32', NULL),
(10, 18, 'Passbook', '234324', 'profile_WuGnSIQ.png', 'inactive', NULL, '2023-04-28 03:03:41', NULL);

-- --------------------------------------------------------

--
-- Table structure for table `login`
--

CREATE TABLE `login` (
  `user_name` varchar(200) NOT NULL,
  `password` varchar(200) NOT NULL,
  `user_type` varchar(200) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `login`
--

INSERT INTO `login` (`user_name`, `password`, `user_type`) VALUES
('admin@gmail.com', 'admin', 'admin'),
('nithin@gmail.com', '1234', 'customer'),
('oliver@gmail.com', '1234', 'customer'),
('raju@gmail.com', '123456', 'customer'),
('renu@gmail.com', '1234', 'customer'),
('test@gmail.com', '1234', 'customer'),
('vipinpunnnacka@gmail.com', '123456', 'customer');

-- --------------------------------------------------------

--
-- Table structure for table `profilecompletion`
--

CREATE TABLE `profilecompletion` (
  `id` bigint(20) UNSIGNED NOT NULL,
  `fk_user_id` bigint(20) UNSIGNED DEFAULT NULL,
  `percentage` varchar(10) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `profilecompletion`
--

INSERT INTO `profilecompletion` (`id`, `fk_user_id`, `percentage`, `created_at`, `updated_at`) VALUES
(1, 13, '20', NULL, NULL),
(2, 12, '80', NULL, NULL),
(3, 14, '20', NULL, NULL),
(4, 16, '20', NULL, NULL),
(5, 17, '20', NULL, NULL),
(6, 18, '100', NULL, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `registration`
--

CREATE TABLE `registration` (
  `id` bigint(20) UNSIGNED NOT NULL,
  `email` varchar(200) NOT NULL,
  `country_code` varchar(200) NOT NULL,
  `phone` varchar(200) NOT NULL,
  `address` text DEFAULT NULL,
  `user_image` varchar(50) DEFAULT NULL,
  `gstin` varchar(200) DEFAULT NULL,
  `email_verified_at` timestamp NULL DEFAULT NULL,
  `password` varchar(200) NOT NULL,
  `confirm_password` varchar(10) NOT NULL,
  `secondary_password` varchar(10) DEFAULT NULL,
  `account_holder_name` varchar(200) DEFAULT NULL,
  `bank_name` varchar(200) DEFAULT NULL,
  `branch_name` varchar(200) DEFAULT NULL,
  `acct_no` varchar(200) DEFAULT NULL,
  `ifsc_code` varchar(200) DEFAULT NULL,
  `income` varchar(10) DEFAULT NULL,
  `phone_otp` varchar(10) DEFAULT NULL,
  `email_otp` varchar(10) DEFAULT NULL,
  `phone_status` varchar(10) DEFAULT NULL,
  `email_status` varchar(20) DEFAULT NULL,
  `user_status` varchar(20) DEFAULT NULL,
  `user_type` varchar(20) DEFAULT NULL,
  `type` varchar(20) DEFAULT NULL,
  `name` varchar(200) NOT NULL,
  `fk_referal_id` varchar(10) NOT NULL,
  `fk_parent_id` varchar(10) NOT NULL,
  `status` varchar(10) NOT NULL,
  `remarks` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `registration`
--

INSERT INTO `registration` (`id`, `email`, `country_code`, `phone`, `address`, `user_image`, `gstin`, `email_verified_at`, `password`, `confirm_password`, `secondary_password`, `account_holder_name`, `bank_name`, `branch_name`, `acct_no`, `ifsc_code`, `income`, `phone_otp`, `email_otp`, `phone_status`, `email_status`, `user_status`, `user_type`, `type`, `name`, `fk_referal_id`, `fk_parent_id`, `status`, `remarks`) VALUES
(12, 'vipinpunnnacka@gmail.com', '', '9496325505', NULL, 'unnamed.jpg', NULL, NULL, '', '', NULL, 'vipin ', 'federal ', 'ranni', '98989809', 'FDL90900', NULL, NULL, NULL, NULL, NULL, 'active', NULL, NULL, 'vipin', '', '', '', NULL),
(13, 'raju@gmail.com', '91', '9867564523', NULL, '1b025e321304eff686e5597bfd698f4a.png', NULL, NULL, '', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'active', NULL, NULL, 'raju', '', '', '', NULL),
(14, 'renu@gmail.com', '91', '9867564534', NULL, NULL, NULL, NULL, '', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'inactive', NULL, NULL, 'Renu', '', '12', '', NULL),
(16, 'test@gmail.com', '91', '9496325505', NULL, NULL, NULL, NULL, '', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'inactive', NULL, NULL, 'test', '', '12', '', NULL),
(17, 'nithin@gmail.com', '91', '9496325505', NULL, NULL, NULL, NULL, '', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'inactive', NULL, NULL, 'nithin', '14', '12', '', NULL),
(18, 'oliver@gmail.com', '91', '9847825727', NULL, 'profile.png', NULL, NULL, '', '', NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 'inactive', NULL, NULL, 'Oliver', '', '14', '', NULL);

-- --------------------------------------------------------

--
-- Table structure for table `settings`
--

CREATE TABLE `settings` (
  `settings_id` bigint(20) UNSIGNED NOT NULL,
  `subscription_fee` varchar(10) DEFAULT NULL,
  `cgst_rate` varchar(10) DEFAULT NULL,
  `cgst_amount` varchar(10) DEFAULT NULL,
  `sgst_rate` varchar(10) DEFAULT NULL,
  `sgst_amount` varchar(10) DEFAULT NULL,
  `gst` varchar(10) DEFAULT NULL,
  `cess` varchar(10) DEFAULT NULL,
  `percentage` varchar(10) DEFAULT NULL,
  `status` varchar(10) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL,
  `cess_` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `settings`
--

INSERT INTO `settings` (`settings_id`, `subscription_fee`, `cgst_rate`, `cgst_amount`, `sgst_rate`, `sgst_amount`, `gst`, `cess`, `percentage`, `status`, `created_at`, `updated_at`, `cess_`) VALUES
(1, '100', '6', '6', '6', '6', '12', '0', NULL, 'active', NULL, NULL, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `subscriptionpayments`
--

CREATE TABLE `subscriptionpayments` (
  `id` bigint(20) UNSIGNED NOT NULL,
  `fk_accept_id` bigint(20) UNSIGNED DEFAULT NULL,
  `subscription_fee` varchar(10) DEFAULT NULL,
  `gst` varchar(10) DEFAULT NULL,
  `amount` varchar(10) DEFAULT NULL,
  `paid_date` varchar(10) DEFAULT NULL,
  `fk_transaction_id` bigint(20) UNSIGNED DEFAULT NULL,
  `month` varchar(10) DEFAULT NULL,
  `year` varchar(10) DEFAULT NULL,
  `status` varchar(10) DEFAULT NULL,
  `commission_amount` decimal(18,2) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `subscriptionpayments`
--

INSERT INTO `subscriptionpayments` (`id`, `fk_accept_id`, `subscription_fee`, `gst`, `amount`, `paid_date`, `fk_transaction_id`, `month`, `year`, `status`, `commission_amount`, `created_at`, `updated_at`) VALUES
(7, 18, '100', NULL, NULL, '2023-04-28', 3, '4', '2023', 'paid', NULL, NULL, NULL),
(8, 14, '100', NULL, NULL, '2023-04-28', 4, '4', '2023', 'paid', NULL, NULL, NULL),
(9, 12, '100', NULL, NULL, '2023-04-28', 5, '4', '2023', 'paid', NULL, NULL, NULL),
(10, 12, '100', NULL, NULL, NULL, NULL, '4', '2023', 'not paid', NULL, NULL, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `tds`
--

CREATE TABLE `tds` (
  `id` int(11) NOT NULL,
  `Tds_percentage` varchar(11) NOT NULL,
  `status` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- --------------------------------------------------------

--
-- Table structure for table `transaction`
--

CREATE TABLE `transaction` (
  `transaction_id` bigint(20) UNSIGNED NOT NULL,
  `invoice_number` varchar(10) DEFAULT NULL,
  `fk_user_id` bigint(20) UNSIGNED DEFAULT NULL,
  `fk_wallet_id` bigint(20) UNSIGNED DEFAULT NULL,
  `subscription_fee` varchar(10) DEFAULT NULL,
  `sgst` varchar(10) DEFAULT NULL,
  `cgst` varchar(10) DEFAULT NULL,
  `cess` varchar(10) DEFAULT NULL,
  `gst` varchar(10) DEFAULT NULL,
  `amount` varchar(10) DEFAULT NULL,
  `date` varchar(10) DEFAULT NULL,
  `paid_from` varchar(10) DEFAULT NULL,
  `reference_no` varchar(10) DEFAULT NULL,
  `status` varchar(20) DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT NULL,
  `updated_at` timestamp NULL DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

--
-- Dumping data for table `transaction`
--

INSERT INTO `transaction` (`transaction_id`, `invoice_number`, `fk_user_id`, `fk_wallet_id`, `subscription_fee`, `sgst`, `cgst`, `cess`, `gst`, `amount`, `date`, `paid_from`, `reference_no`, `status`, `created_at`, `updated_at`) VALUES
(1, NULL, 12, NULL, '100', '6', '6', '0', '12', '112', '2023-04-21', 'card', '', 'paid', NULL, NULL),
(2, NULL, 18, NULL, '100', '6', '6', '0', '12', '112', '2023-04-28', 'card', '', 'paid', NULL, NULL),
(3, NULL, 18, NULL, '100', '6', '6', '0', '12', '112', '2023-04-28', 'card', '', 'paid', NULL, NULL),
(4, NULL, 14, NULL, '100', '6', '6', '0', '12', '112', '2023-04-28', 'card', '', 'paid', NULL, NULL),
(5, NULL, 12, NULL, '100', '6', '6', '0', '12', '112', '2023-04-28', 'card', '', 'paid', NULL, NULL);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `auth_group`
--
ALTER TABLE `auth_group`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indexes for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  ADD KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`);

--
-- Indexes for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`);

--
-- Indexes for table `auth_user`
--
ALTER TABLE `auth_user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indexes for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  ADD KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`);

--
-- Indexes for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  ADD KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`);

--
-- Indexes for table `cards`
--
ALTER TABLE `cards`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `commission_payments`
--
ALTER TABLE `commission_payments`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `commission_requests`
--
ALTER TABLE `commission_requests`
  ADD PRIMARY KEY (`request_id`),
  ADD KEY `commission_requests_fk_user_id_foreign` (`fk_user_id`);

--
-- Indexes for table `commission_settings`
--
ALTER TABLE `commission_settings`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD PRIMARY KEY (`id`),
  ADD KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  ADD KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`);

--
-- Indexes for table `django_content_type`
--
ALTER TABLE `django_content_type`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`);

--
-- Indexes for table `django_migrations`
--
ALTER TABLE `django_migrations`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `django_session`
--
ALTER TABLE `django_session`
  ADD PRIMARY KEY (`session_key`),
  ADD KEY `django_session_expire_date_a5c62663` (`expire_date`);

--
-- Indexes for table `enquiries`
--
ALTER TABLE `enquiries`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `incomedetails`
--
ALTER TABLE `incomedetails`
  ADD PRIMARY KEY (`income_id`);

--
-- Indexes for table `kyc_documents`
--
ALTER TABLE `kyc_documents`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `login`
--
ALTER TABLE `login`
  ADD PRIMARY KEY (`user_name`);

--
-- Indexes for table `profilecompletion`
--
ALTER TABLE `profilecompletion`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `registration`
--
ALTER TABLE `registration`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `settings`
--
ALTER TABLE `settings`
  ADD PRIMARY KEY (`settings_id`);

--
-- Indexes for table `subscriptionpayments`
--
ALTER TABLE `subscriptionpayments`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `tds`
--
ALTER TABLE `tds`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `transaction`
--
ALTER TABLE `transaction`
  ADD PRIMARY KEY (`transaction_id`),
  ADD UNIQUE KEY `invoice_number` (`invoice_number`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `auth_group`
--
ALTER TABLE `auth_group`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_permission`
--
ALTER TABLE `auth_permission`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=77;

--
-- AUTO_INCREMENT for table `auth_user`
--
ALTER TABLE `auth_user`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `cards`
--
ALTER TABLE `cards`
  MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `commission_payments`
--
ALTER TABLE `commission_payments`
  MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `commission_requests`
--
ALTER TABLE `commission_requests`
  MODIFY `request_id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=16;

--
-- AUTO_INCREMENT for table `commission_settings`
--
ALTER TABLE `commission_settings`
  MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `django_content_type`
--
ALTER TABLE `django_content_type`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=20;

--
-- AUTO_INCREMENT for table `django_migrations`
--
ALTER TABLE `django_migrations`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=19;

--
-- AUTO_INCREMENT for table `enquiries`
--
ALTER TABLE `enquiries`
  MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `incomedetails`
--
ALTER TABLE `incomedetails`
  MODIFY `income_id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT for table `kyc_documents`
--
ALTER TABLE `kyc_documents`
  MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT for table `profilecompletion`
--
ALTER TABLE `profilecompletion`
  MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `registration`
--
ALTER TABLE `registration`
  MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=19;

--
-- AUTO_INCREMENT for table `settings`
--
ALTER TABLE `settings`
  MODIFY `settings_id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `subscriptionpayments`
--
ALTER TABLE `subscriptionpayments`
  MODIFY `id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT for table `tds`
--
ALTER TABLE `tds`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `transaction`
--
ALTER TABLE `transaction`
  MODIFY `transaction_id` bigint(20) UNSIGNED NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Constraints for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Constraints for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
