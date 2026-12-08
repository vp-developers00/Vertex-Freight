<?php
/**
 * Vertex Freight theme functions.
 *
 * On activation the theme creates every website page from inc/content/*.html,
 * sets the static home page and pretty permalinks, and stores SEO titles,
 * descriptions and structured data for each page.
 *
 * @package Vertex_Freight
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'VF_VERSION', '1.3.9' );
// Last release that changed page content. Code-only releases don't ask you to update pages.
define( 'VF_CONTENT_VERSION', '1.2.1' );
define( 'VF_PHONE', '0448 305 167' );
define( 'VF_TEL', '+61448305167' );
define( 'VF_EMAIL', 'info@vertexfreight.com.au' );
define( 'VF_ABN', '21 689 570 367' );
define( 'VF_FONTS', 'https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600&family=Barlow+Semi+Condensed:wght@600;700&display=swap' );

/* -------------------------------------------------------------------------
 * Theme setup and assets
 * ---------------------------------------------------------------------- */

function vf_setup() {
	add_theme_support( 'title-tag' );
	add_theme_support( 'post-thumbnails' );
	add_theme_support( 'responsive-embeds' );
	add_theme_support( 'html5', array( 'search-form', 'comment-form', 'comment-list', 'gallery', 'caption', 'style', 'script' ) );
}
add_action( 'after_setup_theme', 'vf_setup' );

function vf_assets() {
	wp_enqueue_style( 'vf-fonts', VF_FONTS, array(), null );
	wp_enqueue_style( 'vf-style', get_stylesheet_uri(), array( 'vf-fonts' ), VF_VERSION );
	wp_enqueue_script( 'vf-site', get_template_directory_uri() . '/assets/site.js', array(), VF_VERSION, true );
}
add_action( 'wp_enqueue_scripts', 'vf_assets' );

function vf_resource_hints( $urls, $relation ) {
	if ( 'preconnect' === $relation ) {
		$urls[] = 'https://fonts.googleapis.com';
		$urls[] = array(
			'href'        => 'https://fonts.gstatic.com',
			'crossorigin' => 'anonymous',
		);
	}
	return $urls;
}
add_filter( 'wp_resource_hints', 'vf_resource_hints', 10, 2 );

// Lighter pages: drop the emoji script WordPress adds by default.
remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
remove_action( 'wp_print_styles', 'print_emoji_styles' );

/* -------------------------------------------------------------------------
 * Helpers
 * ---------------------------------------------------------------------- */

function vf_read_file( $path ) {
	if ( ! is_readable( $path ) ) {
		return '';
	}
	$contents = file_get_contents( $path ); // phpcs:ignore WordPress.WP.AlternativeFunctions.file_get_contents_file_get_contents
	return ( false === $contents ) ? '' : $contents;
}

/**
 * URL of a theme page by slug ('' or 'home' is the home page).
 */
function vf_url( $slug ) {
	static $cache = array();
	$slug = (string) $slug;
	if ( '' === $slug || 'home' === $slug ) {
		return home_url( '/' );
	}
	if ( 'news' === $slug ) {
		$posts_page = (int) get_option( 'page_for_posts' );
		if ( $posts_page && 'publish' === get_post_status( $posts_page ) ) {
			return get_permalink( $posts_page );
		}
	}
	if ( ! isset( $cache[ $slug ] ) ) {
		$page           = get_page_by_path( $slug, OBJECT, 'page' );
		$cache[ $slug ] = $page ? get_permalink( $page ) : home_url( '/' . $slug . '/' );
	}
	return $cache[ $slug ];
}

/**
 * Prints aria-current for the active menu item. $kids are child page slugs.
 */
function vf_current( $slug, $kids = array() ) {
	if ( in_array( 'news', array_merge( array( $slug ), (array) $kids ), true ) && vf_is_news_view() ) {
		echo ' aria-current="page"';
		return;
	}
	if ( ! is_page() ) {
		return;
	}
	$obj     = get_queried_object();
	$current = ( $obj && isset( $obj->post_name ) ) ? $obj->post_name : '';
	if ( $current === $slug || in_array( $current, (array) $kids, true ) ) {
		echo ' aria-current="page"';
	}
}

/**
 * True on the News page, single posts and post archives.
 */
function vf_is_news_view() {
	return ( is_home() && ! is_front_page() ) || is_singular( 'post' ) || is_category() || is_tag() || is_date() || is_author();
}

function vf_icon( $name ) {
	$paths = array(
		'clock'    => '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
		'phone'    => '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
		'mail'     => '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
		'calendar' => '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
	);
	if ( ! isset( $paths[ $name ] ) ) {
		return '';
	}
	return '<svg class="ic" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">' . $paths[ $name ] . '</svg>';
}

function vf_chevrons() {
	return '<svg class="chev-bg" viewBox="0 0 1400 860" preserveAspectRatio="xMaxYMid slice" aria-hidden="true" focusable="false"><polygon points="0,0 531,430 0,860 213,430" fill="#ffffff" opacity=".035"/><polygon points="414,0 945,430 414,860 627,430" fill="#6DA7EC" opacity=".07"/><polygon points="829,0 1360,430 829,860 1042,430" fill="#6DA7EC" opacity=".12"/></svg>';
}

/**
 * Shortens text to $max characters at a word boundary.
 */
function vf_clip( $text, $max = 158 ) {
	$text = trim( preg_replace( '/\s+/u', ' ', wp_strip_all_tags( (string) $text ) ) );
	if ( function_exists( 'mb_strlen' ) && mb_strlen( $text ) > $max ) {
		$cut  = mb_substr( $text, 0, $max - 1 );
		$last = mb_strrpos( $cut, ' ' );
		$text = rtrim( ( $last ? mb_substr( $cut, 0, $last ) : $cut ), " ,.;:-" ) . '…';
	}
	return $text;
}

function vf_reading_minutes( $post_id ) {
	$words = str_word_count( wp_strip_all_tags( strip_shortcodes( (string) get_post_field( 'post_content', $post_id ) ) ) );
	return max( 1, (int) ceil( $words / 220 ) );
}

/**
 * Sidebar for news pages: contact card, latest articles and services.
 */
function vf_news_aside( $exclude_id = 0, $show_recent = true ) {
	$recent = ! $show_recent ? array() : get_posts(
		array(
			'numberposts'         => 4,
			'post__not_in'        => $exclude_id ? array( $exclude_id ) : array(),
			'ignore_sticky_posts' => true,
			'no_found_rows'       => true,
		)
	);
	$services = array(
		'contract-logistics'            => 'Contract logistics',
		'local-delivery'                => 'Local delivery',
		'linehaul-transport'            => 'Linehaul transport',
		'interstate-transport'          => 'Interstate transport',
		'point-to-point-transport'      => 'Point-to-point and full loads',
		'mining-equipment-transport'    => 'Mining equipment transport',
		'machinery-generator-transport' => 'Machinery and generator transport',
		'general-freight'               => 'General freight',
	);
	$html  = '<aside class="side">';
	$html .= '<div class="side-card"><h2>Talk to our team</h2><p>We answer 24 hours a day, 7 days a week. Tell us what you\'re moving and where it needs to go.</p>';
	$html .= '<a class="side-phone" href="tel:' . esc_attr( VF_TEL ) . '">' . vf_icon( 'phone' ) . esc_html( VF_PHONE ) . '</a>';
	$html .= '<a class="side-mail" href="mailto:' . esc_attr( VF_EMAIL ) . '">' . vf_icon( 'mail' ) . esc_html( VF_EMAIL ) . '</a>';
	$html .= '<a class="btn btn-primary btn-block" href="' . esc_url( vf_url( 'contact' ) ) . '">Get a quote</a></div>';
	if ( $recent ) {
		$html .= '<nav class="side-nav side-news" aria-label="Latest news"><h2>Latest news</h2><ul>';
		foreach ( $recent as $item ) {
			$html .= '<li><a href="' . esc_url( get_permalink( $item ) ) . '">' . esc_html( get_the_title( $item ) ) . '<time datetime="' . esc_attr( get_the_date( 'c', $item ) ) . '">' . esc_html( get_the_date( 'j M Y', $item ) ) . '</time></a></li>';
		}
		$html .= '</ul></nav>';
	}
	$html .= '<nav class="side-nav" aria-label="Our services"><h2>Our services</h2><ul>';
	foreach ( $services as $slug => $label ) {
		$html .= '<li><a href="' . esc_url( vf_url( $slug ) ) . '">' . esc_html( $label ) . '</a></li>';
	}
	$html .= '</ul></nav></aside>';
	echo $html; // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped -- escaped above.
}

function vf_cta_band( $heading, $text ) {
	echo '<section class="cta-band">' . vf_chevrons() . '<div class="wrap"><div><h2>' . esc_html( $heading ) . '</h2><p>' . esc_html( $text ) . '</p></div>' // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped
		. '<div class="btn-row"><a class="btn btn-primary" href="' . esc_url( vf_url( 'contact' ) ) . '">Get a quote</a>'
		. '<a class="btn btn-ghost" href="tel:' . esc_attr( VF_TEL ) . '">' . vf_icon( 'phone' ) . esc_html( VF_PHONE ) . '</a></div></div></section>'; // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped
}

function vf_resolve_tokens( $content ) {
	return preg_replace_callback(
		'/\{\{vf:([a-z0-9-]*)\}\}/',
		function ( $m ) {
			return esc_url( vf_url( $m[1] ) );
		},
		$content
	);
}

function vf_pages_manifest() {
	$data = json_decode( vf_read_file( get_template_directory() . '/inc/pages.json' ), true );
	return is_array( $data ) ? $data : array();
}

/* -------------------------------------------------------------------------
 * Site setup: create pages, home page, permalinks
 * ---------------------------------------------------------------------- */

/**
 * Creates any missing pages. With $overwrite, existing pages that share a
 * slug get the theme content too.
 *
 * @param bool $overwrite Replace content of existing pages.
 * @return array Report of created, updated and skipped page titles.
 */
function vf_setup_site( $overwrite = false ) {
	$report = array(
		'created' => array(),
		'updated' => array(),
		'skipped' => array(),
		'removed' => array(),
	);
	$pages  = vf_pages_manifest();
	if ( empty( $pages ) ) {
		return $report;
	}

	global $wp_rewrite;
	if ( '' === (string) get_option( 'permalink_structure' ) && $wp_rewrite instanceof WP_Rewrite ) {
		$wp_rewrite->set_permalink_structure( '/%postname%/' );
	}

	// Pages are credited to the current user, or to the first administrator when setup runs on a visitor request.
	$author = get_current_user_id();
	if ( ! $author ) {
		$admins = get_users(
			array(
				'role'   => 'administrator',
				'number' => 1,
				'fields' => 'ID',
			)
		);
		$author = $admins ? (int) $admins[0] : 0;
	}

	$ids  = array();
	$todo = array();
	foreach ( $pages as $pg ) {
		$existing = get_page_by_path( $pg['slug'], OBJECT, 'page' );
		if ( $existing ) {
			$ids[ $pg['slug'] ] = (int) $existing->ID;
			if ( $overwrite ) {
				$todo[]              = $pg;
				$report['updated'][] = $pg['title'];
			} else {
				$report['skipped'][] = $pg['title'];
			}
			continue;
		}
		$id = wp_insert_post(
			wp_slash(
				array(
					'post_type'      => 'page',
					'post_status'    => 'publish',
					'post_author'    => $author,
					'post_title'     => $pg['title'],
					'post_name'      => $pg['slug'],
					'post_content'   => '',
					'menu_order'     => (int) $pg['order'],
					'comment_status' => 'closed',
					'ping_status'    => 'closed',
				)
			),
			true
		);
		if ( is_wp_error( $id ) || ! $id ) {
			continue;
		}
		$ids[ $pg['slug'] ]  = (int) $id;
		$todo[]              = $pg;
		$report['created'][] = $pg['title'];
	}

	// Every page now exists, so internal links resolve to real addresses.
	kses_remove_filters();
	foreach ( $todo as $pg ) {
		$id      = $ids[ $pg['slug'] ];
		$content = vf_read_file( get_template_directory() . '/inc/content/' . basename( $pg['file'] ) );
		wp_update_post(
			wp_slash(
				array(
					'ID'           => $id,
					'post_content' => vf_resolve_tokens( $content ),
				)
			)
		);
		update_post_meta( $id, '_vf_managed', 1 );
		update_post_meta( $id, '_vf_seo_title', $pg['seo_title'] );
		update_post_meta( $id, '_vf_desc', $pg['desc'] );
		update_post_meta( $id, '_vf_schema', wp_slash( $pg['schema'] ) );
		// Pre-fill the popular SEO plugins so titles and descriptions carry over if one is installed later.
		update_post_meta( $id, '_yoast_wpseo_title', $pg['seo_title'] );
		update_post_meta( $id, '_yoast_wpseo_metadesc', $pg['desc'] );
		update_post_meta( $id, 'rank_math_title', $pg['seo_title'] );
		update_post_meta( $id, 'rank_math_description', $pg['desc'] );
	}
	kses_init_filters();

	// Move pages from an older theme version that are no longer part of the site to the bin.
	$slugs   = wp_list_pluck( $pages, 'slug' );
	$managed = get_posts(
		array(
			'post_type'   => 'page',
			'post_status' => array( 'publish', 'draft', 'private', 'pending' ),
			'numberposts' => -1,
			'meta_key'    => '_vf_managed', // phpcs:ignore WordPress.DB.SlowDBQuery.slow_db_query_meta_key
			'meta_value'  => '1', // phpcs:ignore WordPress.DB.SlowDBQuery.slow_db_query_meta_value
		)
	);
	foreach ( $managed as $old ) {
		if ( ! in_array( $old->post_name, $slugs, true ) ) {
			wp_trash_post( $old->ID );
			$report['removed'][] = $old->post_title;
		}
	}

	if ( isset( $ids['home'] ) ) {
		update_option( 'show_on_front', 'page' );
		update_option( 'page_on_front', $ids['home'] );
	}
	flush_rewrite_rules();
	update_option( 'vf_setup_version', VF_VERSION );
	return $report;
}

/**
 * Runs setup safely: one run at a time, and any error is stored and shown in the dashboard
 * instead of breaking the site.
 */
function vf_run_setup_safely( $overwrite = false ) {
	$started = (int) get_option( 'vf_setup_running', 0 );
	if ( $started && ( time() - $started ) < 120 ) {
		return;
	}
	update_option( 'vf_setup_running', time(), false );
	try {
		$report = vf_setup_site( $overwrite );
		if ( empty( $report['created'] ) && empty( $report['updated'] ) && empty( $report['skipped'] ) ) {
			update_option( 'vf_setup_failed', 'The theme could not read its list of pages (inc/pages.json).', false );
		} else {
			delete_option( 'vf_setup_failed' );
			set_transient( 'vf_setup_report', $report, 600 );
		}
	} catch ( Throwable $e ) {
		update_option( 'vf_setup_failed', $e->getMessage() . ' (' . basename( $e->getFile() ) . ' line ' . $e->getLine() . ')', false );
	}
	delete_option( 'vf_setup_running' );
}

function vf_on_activate() {
	vf_run_setup_safely( false );
}
add_action( 'after_switch_theme', 'vf_on_activate' );

/**
 * First-time setup fallback: if activation did not complete setup (some hosts activate themes
 * without firing after_switch_theme), run it once on the next page load.
 */
function vf_maybe_first_setup() {
	if ( get_option( 'vf_setup_version' ) || get_option( 'vf_setup_failed' ) ) {
		return;
	}
	vf_run_setup_safely( false );
}
add_action( 'init', 'vf_maybe_first_setup', 100 );

function vf_admin_notice() {
	if ( ! current_user_can( 'edit_theme_options' ) ) {
		return;
	}
	$failed = (string) get_option( 'vf_setup_failed' );
	if ( '' !== $failed ) {
		echo '<div class="notice notice-error"><p><strong>' . esc_html__( 'Vertex Freight setup could not finish.', 'vertex-freight' ) . '</strong> ' . esc_html( $failed ) . '</p>';
		echo '<form method="post" action="' . esc_url( admin_url( 'admin-post.php' ) ) . '" style="margin:0 0 10px">';
		echo '<input type="hidden" name="action" value="vf_run_setup">';
		wp_nonce_field( 'vf_run_setup' );
		echo '<button type="submit" class="button button-primary">' . esc_html__( 'Try setup again', 'vertex-freight' ) . '</button></form></div>';
		return;
	}
	$report = get_transient( 'vf_setup_report' );
	if ( ! is_array( $report ) ) {
		$installed = (string) get_option( 'vf_setup_version' );
		if ( '' !== $installed && version_compare( $installed, VF_CONTENT_VERSION, '<' ) ) {
			echo '<div class="notice notice-info"><p><strong>' . esc_html__( 'New Vertex Freight website content is ready.', 'vertex-freight' ) . '</strong> ';
			esc_html_e( 'Update your pages to the latest wording, services and layout. Pages you created yourself are not touched.', 'vertex-freight' );
			echo '</p><form method="post" action="' . esc_url( admin_url( 'admin-post.php' ) ) . '" style="margin:0 0 10px">';
			echo '<input type="hidden" name="action" value="vf_run_setup"><input type="hidden" name="overwrite" value="1">';
			wp_nonce_field( 'vf_run_setup' );
			echo '<button type="submit" class="button button-primary">' . esc_html__( 'Update website pages', 'vertex-freight' ) . '</button></form></div>';
		}
		return;
	}
	delete_transient( 'vf_setup_report' );
	echo '<div class="notice notice-success is-dismissible"><p><strong>' . esc_html__( 'Vertex Freight setup finished.', 'vertex-freight' ) . '</strong> ';
	printf(
		/* translators: 1: created count, 2: updated count. */
		esc_html__( 'Pages created: %1$d. Pages updated: %2$d.', 'vertex-freight' ),
		count( $report['created'] ),
		count( $report['updated'] )
	);
	if ( ! empty( $report['removed'] ) ) {
		echo ' ' . esc_html__( 'Old pages moved to the bin:', 'vertex-freight' ) . ' ' . esc_html( implode( ', ', $report['removed'] ) ) . '.';
	}
	echo ' <a href="' . esc_url( home_url( '/' ) ) . '" target="_blank" rel="noopener">' . esc_html__( 'View the website', 'vertex-freight' ) . '</a></p>';
	if ( ! empty( $report['skipped'] ) ) {
		echo '<p>' . esc_html__( 'These pages already existed, so they were left unchanged:', 'vertex-freight' ) . ' <strong>' . esc_html( implode( ', ', $report['skipped'] ) ) . '</strong>. ';
		echo '<a href="' . esc_url( admin_url( 'themes.php?page=vf-setup' ) ) . '">' . esc_html__( 'Replace them with the Vertex Freight content', 'vertex-freight' ) . '</a></p>';
	}
	echo '</div>';
}
add_action( 'admin_notices', 'vf_admin_notice' );

/**
 * Updates the B-double diagram inside pages that were created before 1.2.6.
 * Runs once; only touches the diagram, never the rest of the page.
 */
function vf_migrate_bdouble_diagram() {
	if ( get_option( 'vf_migrated_bdouble' ) || ! get_option( 'vf_setup_version' ) ) {
		return;
	}
	update_option( 'vf_migrated_bdouble', 'running', false );
	$svg     = require get_template_directory() . '/inc/migrate-bdouble.php';
	$changed = array();
	kses_remove_filters();
	$pages = get_posts(
		array(
			'post_type'   => 'page',
			'post_status' => array( 'publish', 'draft', 'private', 'pending', 'future' ),
			'numberposts' => -1,
		)
	);
	foreach ( $pages as $page ) {
		$updated = preg_replace_callback(
			'#<svg class="combo" viewBox="0 0 364 66"[^>]*>.*?</svg>#s',
			function () use ( $svg ) {
				return trim( $svg );
			},
			$page->post_content
		);
		if ( is_string( $updated ) && $updated !== $page->post_content ) {
			wp_update_post( wp_slash( array( 'ID' => $page->ID, 'post_content' => $updated ) ) );
			$changed[] = $page->post_name;
		}
	}
	kses_init_filters();
	update_option( 'vf_migrated_bdouble', VF_VERSION . ': ' . ( $changed ? implode( ', ', $changed ) : 'no pages needed it' ), false );
}
add_action( 'init', 'vf_migrate_bdouble_diagram', 120 );

/**
 * Adds pages introduced after the site was first set up (1.2.7: the free tools).
 * Runs once and only creates pages that don't exist, so nothing you've edited is touched.
 */
function vf_add_new_pages() {
	$new = array( 'tools', 'truck-load-planner', 'fuel-levy-calculator' );
	if ( get_option( 'vf_pages_added_127' ) || ! get_option( 'vf_setup_version' ) ) {
		return;
	}
	update_option( 'vf_pages_added_127', 'running', false );
	$admins = get_users(
		array(
			'role'   => 'administrator',
			'number' => 1,
			'fields' => 'ID',
		)
	);
	$author = $admins ? (int) $admins[0] : 0;
	$todo   = array();
	foreach ( vf_pages_manifest() as $pg ) {
		if ( ! in_array( $pg['slug'], $new, true ) || get_page_by_path( $pg['slug'], OBJECT, 'page' ) ) {
			continue;
		}
		$id = wp_insert_post(
			wp_slash(
				array(
					'post_type'      => 'page',
					'post_status'    => 'publish',
					'post_author'    => $author,
					'post_title'     => $pg['title'],
					'post_name'      => $pg['slug'],
					'post_content'   => '',
					'menu_order'     => (int) $pg['order'],
					'comment_status' => 'closed',
					'ping_status'    => 'closed',
				)
			),
			true
		);
		if ( ! is_wp_error( $id ) && $id ) {
			$todo[ (int) $id ] = $pg;
		}
	}
	// Fill content once every new page exists, so links between them resolve.
	kses_remove_filters();
	foreach ( $todo as $id => $pg ) {
		$content = vf_read_file( get_template_directory() . '/inc/content/' . basename( $pg['file'] ) );
		wp_update_post(
			wp_slash(
				array(
					'ID'           => $id,
					'post_content' => vf_resolve_tokens( $content ),
				)
			)
		);
		update_post_meta( $id, '_vf_managed', 1 );
		update_post_meta( $id, '_vf_seo_title', $pg['seo_title'] );
		update_post_meta( $id, '_vf_desc', $pg['desc'] );
		update_post_meta( $id, '_vf_schema', wp_slash( $pg['schema'] ) );
		update_post_meta( $id, '_yoast_wpseo_title', $pg['seo_title'] );
		update_post_meta( $id, '_yoast_wpseo_metadesc', $pg['desc'] );
		update_post_meta( $id, 'rank_math_title', $pg['seo_title'] );
		update_post_meta( $id, 'rank_math_description', $pg['desc'] );
	}
	kses_init_filters();
	update_option( 'vf_pages_added_127', VF_VERSION . ': ' . ( $todo ? implode( ', ', wp_list_pluck( $todo, 'slug' ) ) : 'none needed' ), false );
}
add_action( 'init', 'vf_add_new_pages', 115 );

/**
 * Rewrites pages from the theme's content, with their titles, descriptions and structured data.
 */
function vf_refresh_pages( $slugs ) {
	$done = array();
	kses_remove_filters();
	foreach ( vf_pages_manifest() as $pg ) {
		if ( ! in_array( $pg['slug'], $slugs, true ) ) {
			continue;
		}
		$page = get_page_by_path( $pg['slug'], OBJECT, 'page' );
		if ( ! $page ) {
			continue;
		}
		$content = vf_read_file( get_template_directory() . '/inc/content/' . basename( $pg['file'] ) );
		if ( '' === $content ) {
			continue;
		}
		wp_update_post( wp_slash( array( 'ID' => $page->ID, 'post_content' => vf_resolve_tokens( $content ) ) ) );
		update_post_meta( $page->ID, '_vf_managed', 1 );
		update_post_meta( $page->ID, '_vf_seo_title', $pg['seo_title'] );
		update_post_meta( $page->ID, '_vf_desc', $pg['desc'] );
		update_post_meta( $page->ID, '_vf_schema', wp_slash( $pg['schema'] ) );
		update_post_meta( $page->ID, '_yoast_wpseo_title', $pg['seo_title'] );
		update_post_meta( $page->ID, '_yoast_wpseo_metadesc', $pg['desc'] );
		update_post_meta( $page->ID, 'rank_math_title', $pg['seo_title'] );
		update_post_meta( $page->ID, 'rank_math_description', $pg['desc'] );
		$done[] = $pg['slug'];
	}
	kses_init_filters();
	return $done;
}

/**
 * 1.2.8: new Australia map (Dubbo, Coffs Harbour) in every page that shows it, and refreshed
 * areas, load planner and fuel levy pages. Runs once.
 */
function vf_migrate_128() {
	if ( get_option( 'vf_migrated_128' ) || ! get_option( 'vf_setup_version' ) ) {
		return;
	}
	update_option( 'vf_migrated_128', 'running', false );
	$home = vf_read_file( get_template_directory() . '/inc/content/home.html' );
	$done = array();
	if ( preg_match( '#<svg class="ausmap".*?</svg>#s', $home, $m ) ) {
		$map = $m[0];
		kses_remove_filters();
		foreach ( get_posts( array( 'post_type' => 'page', 'post_status' => array( 'publish', 'draft', 'private' ), 'numberposts' => -1 ) ) as $page ) {
			$new = preg_replace_callback(
				'#<svg class="ausmap".*?</svg>#s',
				function () use ( $map ) {
					return $map;
				},
				$page->post_content
			);
			if ( is_string( $new ) && $new !== $page->post_content ) {
				wp_update_post( wp_slash( array( 'ID' => $page->ID, 'post_content' => $new ) ) );
				$done[] = $page->post_name . ' (map)';
			}
		}
		kses_init_filters();
	}
	$done = array_merge( $done, vf_refresh_pages( array( 'home', 'areas-we-serve', 'truck-load-planner', 'fuel-levy-calculator' ) ) );
	update_option( 'vf_migrated_128', VF_VERSION . ': ' . implode( ', ', $done ), false );
}
add_action( 'init', 'vf_migrate_128', 125 );

/**
 * 1.2.9: maps show trips from all four start points (Newcastle, Central Coast, Singleton, Sydney)
 * to every area served. Refreshes the home and areas pages once.
 */
function vf_migrate_129() {
	if ( get_option( 'vf_migrated_129' ) || ! get_option( 'vf_setup_version' ) ) {
		return;
	}
	update_option( 'vf_migrated_129', 'running', false );
	$done = vf_refresh_pages( array( 'home', 'areas-we-serve' ) );
	update_option( 'vf_migrated_129', VF_VERSION . ': ' . implode( ', ', $done ), false );
}
add_action( 'init', 'vf_migrate_129', 126 );

/**
 * 1.3.0: Vertex Freight mark on the truck cab doors, wider Areas page description.
 */
function vf_migrate_130() {
	if ( get_option( 'vf_migrated_130' ) || ! get_option( 'vf_setup_version' ) ) {
		return;
	}
	update_option( 'vf_migrated_130', 'running', false );
	$done = vf_refresh_pages( array( 'home', 'services', 'fleet', 'areas-we-serve' ) );
	update_option( 'vf_migrated_130', VF_VERSION . ': ' . implode( ', ', $done ), false );
}
add_action( 'init', 'vf_migrate_130', 127 );

/**
 * 1.3.6: Driver licence classes removed from the site copy.
 */
function vf_migrate_136() {
	if ( get_option( 'vf_migrated_136' ) || ! get_option( 'vf_setup_version' ) ) {
		return;
	}
	update_option( 'vf_migrated_136', 'running', false );
	$done = vf_refresh_pages( array( 'home', 'about', 'careers', 'services', 'local-delivery', 'fleet', 'faq' ) );
	update_option( 'vf_migrated_136', VF_VERSION . ': ' . implode( ', ', $done ), false );
}
add_action( 'init', 'vf_migrate_136', 128 );

/**
 * 1.3.8: New phone number (0448 305 167) on every theme page.
 */
function vf_migrate_138() {
	if ( get_option( 'vf_migrated_138' ) || ! get_option( 'vf_setup_version' ) ) {
		return;
	}
	update_option( 'vf_migrated_138', 'running', false );
	$done = vf_refresh_pages( wp_list_pluck( vf_pages_manifest(), 'slug' ) );
	update_option( 'vf_migrated_138', VF_VERSION . ': ' . implode( ', ', $done ), false );
}
add_action( 'init', 'vf_migrate_138', 129 );

/**
 * 1.3.9: Careers page gets the online driver application form.
 */
function vf_migrate_139() {
	if ( get_option( 'vf_migrated_139' ) || ! get_option( 'vf_setup_version' ) ) {
		return;
	}
	update_option( 'vf_migrated_139', 'running', false );
	$done = vf_refresh_pages( array( 'careers' ) );
	update_option( 'vf_migrated_139', VF_VERSION . ': ' . implode( ', ', $done ), false );
}
add_action( 'init', 'vf_migrate_139', 130 );

function vf_admin_menu() {
	add_theme_page( __( 'Vertex Freight setup', 'vertex-freight' ), __( 'Vertex Freight setup', 'vertex-freight' ), 'edit_theme_options', 'vf-setup', 'vf_setup_page' );
}
add_action( 'admin_menu', 'vf_admin_menu' );

function vf_setup_page() {
	if ( ! current_user_can( 'edit_theme_options' ) ) {
		return;
	}
	?>
	<div class="wrap">
		<h1><?php esc_html_e( 'Vertex Freight setup', 'vertex-freight' ); ?></h1>
		<p><?php esc_html_e( 'The theme creates these pages automatically. Run setup again to recreate any page you deleted.', 'vertex-freight' ); ?></p>
		<table class="widefat striped" style="max-width:900px">
			<thead><tr><th><?php esc_html_e( 'Page', 'vertex-freight' ); ?></th><th><?php esc_html_e( 'Status', 'vertex-freight' ); ?></th></tr></thead>
			<tbody>
			<?php foreach ( vf_pages_manifest() as $pg ) : ?>
				<?php $existing = get_page_by_path( $pg['slug'], OBJECT, 'page' ); ?>
				<tr>
					<td><?php echo esc_html( $pg['title'] ); ?></td>
					<td>
					<?php if ( $existing ) : ?>
						<a href="<?php echo esc_url( get_permalink( $existing ) ); ?>" target="_blank" rel="noopener"><?php esc_html_e( 'View', 'vertex-freight' ); ?></a> |
						<a href="<?php echo esc_url( get_edit_post_link( $existing->ID ) ); ?>"><?php esc_html_e( 'Edit', 'vertex-freight' ); ?></a>
						<?php echo get_post_meta( $existing->ID, '_vf_managed', true ) ? '' : ' &mdash; ' . esc_html__( 'not using theme content', 'vertex-freight' ); ?>
					<?php else : ?>
						<strong><?php esc_html_e( 'Missing', 'vertex-freight' ); ?></strong>
					<?php endif; ?>
					</td>
				</tr>
			<?php endforeach; ?>
			</tbody>
		</table>
		<form method="post" action="<?php echo esc_url( admin_url( 'admin-post.php' ) ); ?>" style="margin-top:20px">
			<input type="hidden" name="action" value="vf_run_setup">
			<?php wp_nonce_field( 'vf_run_setup' ); ?>
			<p><label><input type="checkbox" name="overwrite" value="1"> <?php esc_html_e( 'Also replace the content of existing pages with the Vertex Freight content (any edits you made to those pages will be lost)', 'vertex-freight' ); ?></label></p>
			<?php submit_button( __( 'Run setup', 'vertex-freight' ) ); ?>
		</form>
		<h2><?php esc_html_e( 'Quote form emails', 'vertex-freight' ); ?></h2>
		<p>
			<?php
			printf(
				/* translators: %s: email address. */
				esc_html__( 'Quote requests from the contact page are emailed to %s. If test requests do not arrive, install the free WP Mail SMTP plugin and connect it to your Google Workspace account.', 'vertex-freight' ),
				'<strong>' . esc_html( vf_quote_recipient() ) . '</strong>'
			);
			?>
		</p>
	</div>
	<?php
}

function vf_run_setup() {
	if ( ! current_user_can( 'edit_theme_options' ) ) {
		wp_die( esc_html__( 'You are not allowed to do this.', 'vertex-freight' ) );
	}
	check_admin_referer( 'vf_run_setup' );
	delete_option( 'vf_setup_failed' );
	delete_option( 'vf_setup_running' );
	vf_run_setup_safely( ! empty( $_POST['overwrite'] ) );
	wp_safe_redirect( admin_url( 'themes.php?page=vf-setup' ) );
	exit;
}
add_action( 'admin_post_vf_run_setup', 'vf_run_setup' );

/**
 * 301-redirect addresses used by an older theme version to their new pages.
 */
function vf_redirect_old_urls() {
	if ( ! is_404() ) {
		return;
	}
	$map = json_decode( vf_read_file( get_template_directory() . '/inc/redirects.json' ), true );
	if ( ! is_array( $map ) ) {
		return;
	}
	$uri  = isset( $_SERVER['REQUEST_URI'] ) ? sanitize_text_field( wp_unslash( $_SERVER['REQUEST_URI'] ) ) : '';
	$path = trim( (string) wp_parse_url( $uri, PHP_URL_PATH ), '/' );
	$base = trim( (string) wp_parse_url( home_url( '/' ), PHP_URL_PATH ), '/' );
	if ( '' !== $base && 0 === strpos( $path, $base ) ) {
		$path = trim( substr( $path, strlen( $base ) ), '/' );
	}
	if ( isset( $map[ $path ] ) ) {
		wp_safe_redirect( vf_url( $map[ $path ] ), 301 );
		exit;
	}
}
add_action( 'template_redirect', 'vf_redirect_old_urls' );

/* -------------------------------------------------------------------------
 * Content output
 * ---------------------------------------------------------------------- */

// Theme pages carry their own HTML layout; stop WordPress adding <p> and <br> tags inside it.
function vf_maybe_disable_autop( $content ) {
	if ( is_page() && in_the_loop() && get_post_meta( get_the_ID(), '_vf_managed', true ) ) {
		remove_filter( 'the_content', 'wpautop' );
	}
	return $content;
}
add_filter( 'the_content', 'vf_maybe_disable_autop', 1 );

/* -------------------------------------------------------------------------
 * SEO: titles, descriptions, social tags, structured data
 * ---------------------------------------------------------------------- */

function vf_seo_plugin_active() {
	return defined( 'WPSEO_VERSION' ) || defined( 'RANK_MATH_VERSION' ) || defined( 'AIOSEO_VERSION' ) || defined( 'SEOPRESS_VERSION' ) || defined( 'THE_SEO_FRAMEWORK_VERSION' );
}

function vf_current_id() {
	return is_singular() ? (int) get_queried_object_id() : 0;
}

function vf_document_title( $title ) {
	if ( vf_seo_plugin_active() ) {
		return $title;
	}
	if ( is_home() && ! is_front_page() ) {
		$paged = max( 1, (int) get_query_var( 'paged' ) );
		return 'Transport and Freight News | Vertex Freight' . ( $paged > 1 ? ' | Page ' . $paged : '' );
	}
	$id = vf_current_id();
	if ( $id ) {
		// Theme page titles, then the "SEO title" a post sets in the editor (Jetpack field).
		foreach ( array( '_vf_seo_title', 'jetpack_seo_html_title' ) as $key ) {
			$custom = trim( (string) get_post_meta( $id, $key, true ) );
			if ( '' !== $custom ) {
				return $custom;
			}
		}
	}
	return $title;
}
add_filter( 'pre_get_document_title', 'vf_document_title', 20 );

// "Post title | Vertex Freight", matching the page titles.
function vf_title_separator() {
	return '|';
}
add_filter( 'document_title_separator', 'vf_title_separator' );

/**
 * Meta description: page setting, then the post's SEO description field
 * (Jetpack's "SEO description" box in the editor), then its excerpt.
 */
function vf_meta_description() {
	$default = 'Newcastle transport partner for contract logistics, local delivery in Newcastle and Sydney, linehaul and interstate freight. Rigids, semis and B-doubles, 24/7.';
	if ( is_home() && ! is_front_page() ) {
		return 'Australian transport and freight news from Vertex Freight in Newcastle NSW: fuel costs, infrastructure projects, new trucks, EVs and what they mean for your freight.';
	}
	if ( is_singular() ) {
		$id = vf_current_id();
		foreach ( array( '_vf_desc', 'advanced_seo_description' ) as $key ) {
			$desc = trim( (string) get_post_meta( $id, $key, true ) );
			if ( '' !== $desc ) {
				return vf_clip( $desc, 160 );
			}
		}
		$excerpt = trim( (string) get_post_field( 'post_excerpt', $id ) );
		if ( '' !== $excerpt ) {
			return vf_clip( $excerpt, 160 );
		}
		if ( is_singular( 'post' ) ) {
			return vf_clip( strip_shortcodes( (string) get_post_field( 'post_content', $id ) ), 158 );
		}
	}
	if ( is_category() || is_tag() ) {
		$desc = trim( wp_strip_all_tags( term_description() ) );
		return '' !== $desc ? vf_clip( $desc, 160 ) : single_term_title( '', false ) . ' news and updates from Vertex Freight, a Newcastle NSW transport company.';
	}
	return $default;
}

/**
 * Sharing image for a post: its featured image, else a card the theme ships
 * at assets/news/<post-slug>.jpg (1200x630), else the site default.
 */
function vf_post_share_image( $id, $fallback ) {
	if ( has_post_thumbnail( $id ) ) {
		$thumb = wp_get_attachment_image_src( get_post_thumbnail_id( $id ), 'full' );
		if ( $thumb ) {
			return array( $thumb[0], (int) $thumb[1], (int) $thumb[2] );
		}
	}
	$slug = get_post_field( 'post_name', $id );
	if ( $slug && is_readable( get_template_directory() . '/assets/news/' . $slug . '.jpg' ) ) {
		return array( get_template_directory_uri() . '/assets/news/' . $slug . '.jpg', 1200, 630 );
	}
	return $fallback;
}

function vf_canonical_url() {
	$paged = max( 1, (int) get_query_var( 'paged' ) );
	if ( is_singular() ) {
		return get_permalink( vf_current_id() );
	}
	$base = '';
	if ( is_home() && ! is_front_page() ) {
		$base = get_permalink( (int) get_option( 'page_for_posts' ) );
	} elseif ( is_category() || is_tag() ) {
		$link = get_term_link( get_queried_object() );
		$base = is_wp_error( $link ) ? '' : $link;
	}
	if ( $base ) {
		// Built from the permalink, so tracking parameters never end up in the canonical URL.
		return $paged > 1 ? trailingslashit( $base ) . user_trailingslashit( 'page/' . $paged, 'paged' ) : $base;
	}
	return home_url( '/' );
}

function vf_head() {
	$assets = get_template_directory_uri() . '/assets';
	if ( ! has_site_icon() ) {
		echo '<link rel="icon" href="' . esc_url( $assets . '/favicon-32.png' ) . '" sizes="32x32">' . "\n";
		echo '<link rel="icon" href="' . esc_url( $assets . '/icon-192.png' ) . '" sizes="192x192">' . "\n";
		echo '<link rel="apple-touch-icon" href="' . esc_url( $assets . '/apple-touch-icon.png' ) . '">' . "\n";
	}
	echo '<meta name="theme-color" content="#1F3149">' . "\n";

	$id = vf_current_id();
	if ( ! vf_seo_plugin_active() ) {
		$desc    = vf_meta_description();
		$url     = vf_canonical_url();
		$title   = wp_get_document_title();
		$article = is_singular( 'post' );
		$image   = array( $assets . '/og-image.jpg', 1200, 630 );
		if ( $article ) {
			$image = vf_post_share_image( $id, $image );
		}
		if ( ( is_home() && ! is_front_page() ) || is_category() ) {
			echo '<link rel="canonical" href="' . esc_url( $url ) . '">' . "\n";
		}
		echo '<meta name="description" content="' . esc_attr( $desc ) . '">' . "\n";
		echo '<meta property="og:type" content="' . ( $article ? 'article' : 'website' ) . '">' . "\n";
		echo '<meta property="og:site_name" content="Vertex Freight">' . "\n";
		echo '<meta property="og:locale" content="en_AU">' . "\n";
		echo '<meta property="og:title" content="' . esc_attr( $title ) . '">' . "\n";
		echo '<meta property="og:description" content="' . esc_attr( $desc ) . '">' . "\n";
		echo '<meta property="og:url" content="' . esc_url( $url ) . '">' . "\n";
		echo '<meta property="og:image" content="' . esc_url( $image[0] ) . '">' . "\n";
		if ( $image[1] && $image[2] ) {
			echo '<meta property="og:image:width" content="' . (int) $image[1] . '"><meta property="og:image:height" content="' . (int) $image[2] . '">' . "\n";
		}
		if ( $article ) {
			echo '<meta property="article:published_time" content="' . esc_attr( get_the_date( 'c', $id ) ) . '">' . "\n";
			echo '<meta property="article:modified_time" content="' . esc_attr( get_the_modified_date( 'c', $id ) ) . '">' . "\n";
		}
		echo '<meta name="twitter:card" content="summary_large_image">' . "\n";
	}

	// Structured data (LocalBusiness, WebSite, WebPage, Service, Breadcrumbs, FAQ).
	$home  = untrailingslashit( home_url() );
	$graph = json_decode( str_replace( array( '{{HOME}}', '{{ASSETS}}' ), array( $home, $assets ), vf_read_file( get_template_directory() . '/inc/site-schema.json' ) ), true );
	if ( ! is_array( $graph ) ) {
		$graph = array();
	}
	if ( $id ) {
		$json = (string) get_post_meta( $id, '_vf_schema', true );
		if ( '' !== $json ) {
			$nodes = json_decode( str_replace( '{{HOME}}', $home, $json ), true );
			if ( is_array( $nodes ) ) {
				$graph = array_merge( $graph, $nodes );
			}
		}
	}
	if ( $graph ) {
		echo '<script type="application/ld+json">' . wp_json_encode(
			array(
				'@context' => 'https://schema.org',
				'@graph'   => $graph,
			),
			JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_HEX_TAG
		) . '</script>' . "\n";
	}
}
add_action( 'wp_head', 'vf_head', 5 );

// The theme prints its own social-sharing tags, so turn off Jetpack's duplicate set
// (Jetpack builds its description from the page text, breadcrumbs included).
function vf_disable_jetpack_open_graph( $enabled ) {
	return vf_seo_plugin_active() ? $enabled : false;
}
add_filter( 'jetpack_enable_open_graph', 'vf_disable_jetpack_open_graph', 99 );

// The theme prints the meta description (and honours Jetpack's per-post SEO description),
// so drop Jetpack's copy to keep one description per page.
function vf_jetpack_seo_meta_tags( $tags ) {
	if ( ! vf_seo_plugin_active() && is_array( $tags ) ) {
		unset( $tags['description'] );
	}
	return $tags;
}
add_filter( 'jetpack_seo_meta_tags', 'vf_jetpack_seo_meta_tags', 99 );

// Keep thin listing pages (tags, dates, authors, search results) out of search results.
function vf_robots( $robots ) {
	if ( ! vf_seo_plugin_active() && ( is_tag() || is_date() || is_author() || is_search() ) ) {
		$robots['noindex'] = true;
		$robots['follow']  = true;
	}
	return $robots;
}
add_filter( 'wp_robots', 'vf_robots' );

/* -------------------------------------------------------------------------
 * Quote form: [vertex_quote_form]
 * ---------------------------------------------------------------------- */

function vf_quote_recipient() {
	return apply_filters( 'vf_quote_recipient', VF_EMAIL );
}

function vf_quote_form_shortcode() {
	$msg = '<p class="form-msg" role="status" aria-live="polite"></p>';
	// phpcs:ignore WordPress.Security.NonceVerification.Recommended -- display only.
	$state = isset( $_GET['quote'] ) ? sanitize_key( wp_unslash( $_GET['quote'] ) ) : '';
	if ( 'sent' === $state ) {
		$msg = '<p class="form-msg" role="status">' . esc_html( sprintf( 'Thanks, your quote request has been sent. We will be in touch shortly. For urgent jobs call %s.', VF_PHONE ) ) . '</p>';
	} elseif ( 'invalid' === $state ) {
		$msg = '<p class="form-msg err" role="alert">' . esc_html__( 'Please fill in your name, phone and a valid email address, then send again.', 'vertex-freight' ) . '</p>';
	} elseif ( 'limit' === $state ) {
		$msg = '<p class="form-msg err" role="alert">' . esc_html( sprintf( 'You have sent several requests in a short time. Please wait a few minutes, or call %s.', VF_PHONE ) ) . '</p>';
	} elseif ( 'error' === $state ) {
		$msg = '<p class="form-msg err" role="alert">' . esc_html( sprintf( 'Your request could not be sent. Please email %1$s or call %2$s.', vf_quote_recipient(), VF_PHONE ) ) . '</p>';
	}
	$tpl = vf_read_file( get_template_directory() . '/inc/quote-form.html' );
	return str_replace(
		array( '%%ACTION%%', '%%TS%%', '%%MSG%%' ),
		array( esc_url( admin_url( 'admin-post.php' ) ), esc_attr( (string) time() ), $msg ),
		$tpl
	);
}
add_shortcode( 'vertex_quote_form', 'vf_quote_form_shortcode' );

/**
 * [vf_tool id="load-planner"] prints one of the free tools and loads its script.
 */
function vf_tool_shortcode( $atts ) {
	$atts = shortcode_atts( array( 'id' => '' ), $atts, 'vf_tool' );
	$id   = sanitize_key( $atts['id'] );
	$file = get_template_directory() . '/inc/tools/' . $id . '.html';
	if ( '' === $id || ! is_readable( $file ) ) {
		return '';
	}
	wp_enqueue_script( 'vf-tool-' . $id, get_template_directory_uri() . '/assets/tools/' . $id . '.js', array(), VF_VERSION, true );
	return str_replace( '{ASSET}', esc_url( get_template_directory_uri() . '/assets' ), vf_resolve_tokens( vf_read_file( $file ) ) );
}
add_shortcode( 'vf_tool', 'vf_tool_shortcode' );

/**
 * The quote form's "Who supplies the trailer?" answer, accepted only from the list the form offers.
 */
function vf_trailer_choice() {
	$allowed = array( 'Not sure yet', 'Vertex Freight to supply the trailer', 'I will supply the trailer', 'No trailer needed (rigid truck)' );
	$value   = vf_post_field( 'trailer', 60 );
	return in_array( $value, $allowed, true ) ? $value : '';
}

function vf_post_field( $key, $max = 500 ) {
	// phpcs:ignore WordPress.Security.NonceVerification.Missing -- public form, protected by honeypot and timing check.
	if ( ! isset( $_POST[ $key ] ) ) {
		return '';
	}
	// phpcs:ignore WordPress.Security.NonceVerification.Missing
	return mb_substr( sanitize_text_field( wp_unslash( $_POST[ $key ] ) ), 0, $max );
}

function vf_handle_quote() {
	$back = wp_get_referer();
	if ( ! $back ) {
		$back = vf_url( 'contact' );
	}
	$back = remove_query_arg( 'quote', $back );
	$back = preg_replace( '/#.*$/', '', $back );

	// Spam checks: hidden field filled in, or form sent within 4 seconds of loading.
	// phpcs:ignore WordPress.Security.NonceVerification.Missing
	$ts = isset( $_POST['vf_ts'] ) ? (int) $_POST['vf_ts'] : 0;
	if ( '' !== vf_post_field( 'website' ) || ( $ts && ( time() - $ts ) < 4 ) ) {
		vf_log_blocked( 'Hidden field filled in or sent too fast', 9, array( 'Name' => vf_post_field( 'name', 120 ), 'Email' => vf_post_field( 'email', 160 ) ) );
		wp_safe_redirect( add_query_arg( 'quote', 'sent', $back ) . '#quote' );
		exit;
	}

	// Rate limit: at most 4 requests from one address in 15 minutes.
	$ip       = vf_client_ip();
	$rate_key = 'vf_q_' . md5( $ip );
	$count    = (int) get_transient( $rate_key );
	if ( $count >= 4 ) {
		wp_safe_redirect( add_query_arg( 'quote', 'limit', $back ) . '#quote' );
		exit;
	}
	set_transient( $rate_key, $count + 1, 15 * MINUTE_IN_SECONDS );

	$name  = vf_post_field( 'name', 120 );
	$phone = vf_post_field( 'phone', 40 );
	$email = sanitize_email( vf_post_field( 'email', 160 ) );
	if ( '' === $name || '' === $phone || ! is_email( $email ) ) {
		wp_safe_redirect( add_query_arg( 'quote', 'invalid', $back ) . '#quote' );
		exit;
	}
	// phpcs:ignore WordPress.Security.NonceVerification.Missing
	$freight = isset( $_POST['freight'] ) ? mb_substr( sanitize_textarea_field( wp_unslash( $_POST['freight'] ) ), 0, 3000 ) : '';

	$fields = array(
		'Name'            => $name,
		'Company'         => vf_post_field( 'company', 160 ),
		'Phone'           => $phone,
		'Email'           => $email,
		'Service'         => vf_post_field( 'service', 120 ),
		'Combination'     => vf_post_field( 'combination', 60 ),
		'Trailer'         => vf_trailer_choice(),
		'Pickup'          => vf_post_field( 'pickup', 200 ),
		'Delivery'        => vf_post_field( 'delivery', 200 ),
		'Preferred date'  => vf_post_field( 'date', 20 ),
		'Approx. weight'  => vf_post_field( 'weight', 80 ),
		'Freight details' => $freight,
	);
	// Duplicate check: the same request sent twice within 10 minutes is only emailed once.
	$dup_key = 'vf_qd_' . md5( strtolower( $email ) . '|' . $freight . '|' . $fields['Pickup'] . '|' . $fields['Delivery'] );
	if ( get_transient( $dup_key ) ) {
		wp_safe_redirect( add_query_arg( 'quote', 'sent', $back ) . '#quote' );
		exit;
	}

	$reasons = array();
	$score   = vf_spam_score( $fields, $ip, $back, $reasons );
	if ( $score >= 4 ) {
		vf_log_blocked( implode( ', ', $reasons ), $score, $fields );
		wp_safe_redirect( add_query_arg( 'quote', 'sent', $back ) . '#quote' );
		exit;
	}
	set_transient( $dup_key, 1, 10 * MINUTE_IN_SECONDS );

	$body = "New quote request from the Vertex Freight website\n\n";
	foreach ( $fields as $label => $value ) {
		if ( '' !== $value ) {
			$body .= $label . ': ' . $value . "\n";
		}
	}
	$subject = sprintf( 'Quote request: %s (%s)', $fields['Service'] ? $fields['Service'] : 'Transport', $name );
	if ( $score >= 2 ) {
		$subject = '[Possible spam] ' . $subject;
		$body   .= "\nSpam check: this request looks like it could be spam (" . implode( ', ', $reasons ) . "). Check before replying.\n";
	}
	// Send from a clear website address instead of WordPress's default wordpress@ sender,
	// and let Reply go straight to the customer.
	$host       = preg_replace( '/^www\./', '', (string) wp_parse_url( home_url(), PHP_URL_HOST ) );
	$from       = apply_filters( 'vf_quote_from', 'noreply@' . $host );
	$reply_name = trim( preg_replace( '/[^\p{L}\p{N} .\'-]/u', '', $name ) );
	$headers    = array(
		'From: Vertex Freight Website <' . $from . '>',
		'Reply-To: ' . ( '' !== $reply_name ? $reply_name . ' <' . $email . '>' : $email ),
	);
	// Branded HTML email, with the plain-text version inside it for mail apps that cannot show HTML.
	$html      = vf_quote_email_html( $fields, $back, $score >= 2 ? $reasons : array() );
	$headers[] = 'Content-Type: text/html; charset=UTF-8';
	$alt       = function ( $phpmailer ) use ( $body ) {
		$phpmailer->AltBody = $body;
	};
	add_action( 'phpmailer_init', $alt );
	$sent = wp_mail( vf_quote_recipient(), $subject, $html, $headers );
	remove_action( 'phpmailer_init', $alt );

	wp_safe_redirect( add_query_arg( 'quote', $sent ? 'sent' : 'error', $back ) . '#quote' );
	exit;
}
add_action( 'admin_post_nopriv_vf_quote', 'vf_handle_quote' );

/* -------------------------------------------------------------------------
 * Driver application form: [vertex_driver_form] on the Careers page.
 * Uses the same email path (wp_mail, sent by WP Mail SMTP), recipient and spam checks as the quote form.
 * ---------------------------------------------------------------------- */

// Kept in step with DRIVER_TRUCKS and DRIVER_WORK in _source/scripts/build.py.
define( 'VF_DRIVER_TRUCKS', array( 'Prime movers', 'Rigid trucks', 'Both prime movers and rigid trucks', 'Still building my experience' ) );
define( 'VF_DRIVER_WORK', array( 'Full time', 'Part time', 'Casual', 'Open to any' ) );
define( 'VF_RESUME_MAX', 5 * 1024 * 1024 );

function vf_driver_form_shortcode() {
	$msg = '<p class="form-msg" role="status" aria-live="polite"></p>';
	// phpcs:ignore WordPress.Security.NonceVerification.Recommended -- display only.
	$state = isset( $_GET['apply'] ) ? sanitize_key( wp_unslash( $_GET['apply'] ) ) : '';
	if ( 'sent' === $state ) {
		$msg = '<p class="form-msg" role="status">' . esc_html__( 'Thanks, your application has been sent. We read every application and will call you if your experience suits the work we have.', 'vertex-freight' ) . '</p>';
	} elseif ( 'invalid' === $state ) {
		$msg = '<p class="form-msg err" role="alert">' . esc_html__( 'Please fill in your name, suburb, phone, a valid email address and your driving experience, tick the consent box, then send again.', 'vertex-freight' ) . '</p>';
	} elseif ( 'file' === $state ) {
		$msg = '<p class="form-msg err" role="alert">' . esc_html__( 'Your resume could not be attached. Please use a PDF or Word (.docx) file up to 5 MB, or send the form without it and email your resume separately.', 'vertex-freight' ) . '</p>';
	} elseif ( 'limit' === $state ) {
		$msg = '<p class="form-msg err" role="alert">' . esc_html( sprintf( 'You have sent several applications in a short time. Please wait a few minutes, or call %s.', VF_PHONE ) ) . '</p>';
	} elseif ( 'error' === $state ) {
		$msg = '<p class="form-msg err" role="alert">' . esc_html( sprintf( 'Your application could not be sent. Please email %1$s or call %2$s.', vf_quote_recipient(), VF_PHONE ) ) . '</p>';
	}
	$tpl = vf_resolve_tokens( vf_read_file( get_template_directory() . '/inc/driver-form.html' ) );
	return str_replace(
		array( '%%ACTION%%', '%%TS%%', '%%MSG%%' ),
		array( esc_url( admin_url( 'admin-post.php' ) ), esc_attr( (string) time() ), $msg ),
		$tpl
	);
}
add_shortcode( 'vertex_driver_form', 'vf_driver_form_shortcode' );

/**
 * A value accepted only from the list the form offers.
 */
function vf_post_choice( $key, $allowed ) {
	$value = vf_post_field( $key, 80 );
	return in_array( $value, $allowed, true ) ? $value : '';
}

/**
 * Checks the optional resume upload. Returns '' when none was sent, false when it can't be accepted,
 * or the path of a private temporary copy named "Resume - <name>.<ext>" that the caller must delete.
 * Only PDF and Word .docx files up to 5 MB are accepted, checked by their contents as well as their
 * name. The file is never saved to the media library or anywhere on the website.
 */
function vf_driver_resume( $name ) {
	// phpcs:ignore WordPress.Security.NonceVerification.Missing
	if ( empty( $_FILES['resume'] ) || ! is_array( $_FILES['resume'] ) || ! isset( $_FILES['resume']['error'] ) || is_array( $_FILES['resume']['error'] ) ) {
		return '';
	}
	$file = $_FILES['resume']; // phpcs:ignore WordPress.Security.NonceVerification.Missing, WordPress.Security.ValidatedSanitizedInput
	if ( UPLOAD_ERR_NO_FILE === (int) $file['error'] ) {
		return '';
	}
	if ( UPLOAD_ERR_OK !== (int) $file['error'] || ! is_uploaded_file( $file['tmp_name'] ) ) {
		return false;
	}
	$size = (int) filesize( $file['tmp_name'] );
	if ( $size < 100 || $size > VF_RESUME_MAX ) {
		return false;
	}
	$ext = strtolower( pathinfo( (string) $file['name'], PATHINFO_EXTENSION ) );
	if ( ! in_array( $ext, array( 'pdf', 'docx' ), true ) ) {
		return false;
	}
	$fh   = fopen( $file['tmp_name'], 'rb' ); // phpcs:ignore WordPress.WP.AlternativeFunctions
	$head = $fh ? (string) fread( $fh, 5 ) : ''; // phpcs:ignore WordPress.WP.AlternativeFunctions
	if ( $fh ) {
		fclose( $fh ); // phpcs:ignore WordPress.WP.AlternativeFunctions
	}
	if ( 'pdf' === $ext && '%PDF-' !== $head ) {
		return false;
	}
	if ( 'docx' === $ext ) {
		if ( "PK\x03\x04" !== substr( $head, 0, 4 ) ) {
			return false;
		}
		// A real Word document, and not one carrying macros.
		if ( class_exists( 'ZipArchive' ) ) {
			$zip = new ZipArchive();
			if ( true !== $zip->open( $file['tmp_name'] ) ) {
				return false;
			}
			$ok = false !== $zip->locateName( 'word/document.xml' ) && false === $zip->locateName( 'word/vbaProject.bin' );
			$zip->close();
			if ( ! $ok ) {
				return false;
			}
		}
	}
	$dir = trailingslashit( get_temp_dir() ) . 'vf-resume-' . wp_generate_password( 16, false );
	if ( ! wp_mkdir_p( $dir ) ) {
		return false;
	}
	$label = trim( preg_replace( '/[^A-Za-z0-9 \'-]/', '', $name ) );
	$path  = $dir . '/' . sanitize_file_name( 'Resume - ' . ( '' !== $label ? $label : 'applicant' ) . '.' . $ext );
	if ( ! copy( $file['tmp_name'], $path ) ) { // phpcs:ignore WordPress.WP.AlternativeFunctions
		@rmdir( $dir ); // phpcs:ignore WordPress.PHP.NoSilencedErrors
		return false;
	}
	return $path;
}

function vf_handle_driver() {
	$back = wp_get_referer();
	if ( ! $back ) {
		$back = vf_url( 'careers' );
	}
	$back = remove_query_arg( 'apply', $back );
	$back = preg_replace( '/#.*$/', '', $back );
	$go   = function ( $state ) use ( $back ) {
		wp_safe_redirect( add_query_arg( 'apply', $state, $back ) . '#apply' );
		exit;
	};

	// Spam checks: hidden field filled in, or form sent within 4 seconds of loading.
	// phpcs:ignore WordPress.Security.NonceVerification.Missing
	$ts = isset( $_POST['vf_ts'] ) ? (int) $_POST['vf_ts'] : 0;
	if ( '' !== vf_post_field( 'website' ) || ( $ts && ( time() - $ts ) < 4 ) ) {
		vf_log_blocked( 'Driver application: hidden field filled in or sent too fast', 9, array( 'Name' => vf_post_field( 'name', 120 ), 'Email' => vf_post_field( 'email', 160 ) ) );
		$go( 'sent' );
	}

	// Rate limit: at most 3 applications from one address in 15 minutes.
	$ip       = vf_client_ip();
	$rate_key = 'vf_d_' . md5( $ip );
	$count    = (int) get_transient( $rate_key );
	if ( $count >= 3 ) {
		$go( 'limit' );
	}
	set_transient( $rate_key, $count + 1, 15 * MINUTE_IN_SECONDS );

	$name   = vf_post_field( 'name', 120 );
	$phone  = vf_post_field( 'phone', 40 );
	$email  = sanitize_email( vf_post_field( 'email', 160 ) );
	$suburb = vf_post_field( 'suburb', 120 );
	// phpcs:ignore WordPress.Security.NonceVerification.Missing
	$experience = isset( $_POST['experience'] ) ? mb_substr( sanitize_textarea_field( wp_unslash( $_POST['experience'] ) ), 0, 3000 ) : '';
	if ( '' === $name || '' === $phone || '' === $suburb || '' === trim( $experience ) || ! is_email( $email ) || 'yes' !== vf_post_field( 'consent', 10 ) ) {
		$go( 'invalid' );
	}

	$fields = array(
		'Name'               => $name,
		'Suburb'             => $suburb,
		'Phone'              => $phone,
		'Email'              => $email,
		'Trucks driven'      => vf_post_choice( 'trucks', VF_DRIVER_TRUCKS ),
		'Work wanted'        => vf_post_choice( 'work', VF_DRIVER_WORK ),
		'Can start'          => vf_post_field( 'start', 120 ),
		'Days and shifts'    => vf_post_field( 'shifts', 160 ),
		'Driving experience' => $experience,
	);
	// Duplicate check: the same application sent twice within 10 minutes is only emailed once.
	$dup_key = 'vf_dd_' . md5( strtolower( $email ) . '|' . $experience );
	if ( get_transient( $dup_key ) ) {
		$go( 'sent' );
	}

	$reasons = array();
	$score   = vf_spam_score( $fields, $ip, $back, $reasons, array( 'Name', 'Suburb', 'Can start', 'Days and shifts', 'Driving experience' ), array( 'Driving experience' ) );
	if ( $score >= 4 ) {
		vf_log_blocked( 'Driver application: ' . implode( ', ', $reasons ), $score, $fields );
		$go( 'sent' );
	}

	// The resume is checked only for applications that passed the spam checks.
	$resume = vf_driver_resume( $name );
	if ( false === $resume ) {
		$go( 'file' );
	}
	set_transient( $dup_key, 1, 10 * MINUTE_IN_SECONDS );

	$body = "New driver application from the Vertex Freight website\n\n";
	foreach ( $fields as $label => $value ) {
		if ( '' !== $value ) {
			$body .= $label . ': ' . $value . "\n";
		}
	}
	$body   .= 'Resume: ' . ( $resume ? 'attached' : 'not sent' ) . "\n";
	$subject = sprintf( 'Driver application: %s (%s)', $name, $suburb );
	if ( $score >= 2 ) {
		$subject = '[Possible spam] ' . $subject;
		$body   .= "\nSpam check: this application looks like it could be spam (" . implode( ', ', $reasons ) . "). Check before replying.\n";
	}
	$host       = preg_replace( '/^www\./', '', (string) wp_parse_url( home_url(), PHP_URL_HOST ) );
	$from       = apply_filters( 'vf_quote_from', 'noreply@' . $host );
	$reply_name = trim( preg_replace( '/[^\p{L}\p{N} .\'-]/u', '', $name ) );
	$headers    = array(
		'From: Vertex Freight Website <' . $from . '>',
		'Reply-To: ' . ( '' !== $reply_name ? $reply_name . ' <' . $email . '>' : $email ),
		'Content-Type: text/html; charset=UTF-8',
	);
	$html = vf_driver_email_html( $fields, (bool) $resume, $back, $score >= 2 ? $reasons : array() );
	$alt  = function ( $phpmailer ) use ( $body ) {
		$phpmailer->AltBody = $body;
	};
	add_action( 'phpmailer_init', $alt );
	$sent = wp_mail( vf_quote_recipient(), $subject, $html, $headers, $resume ? array( $resume ) : array() );
	remove_action( 'phpmailer_init', $alt );

	// The temporary copy of the resume is deleted as soon as the email has gone.
	if ( $resume ) {
		@unlink( $resume ); // phpcs:ignore WordPress.PHP.NoSilencedErrors, WordPress.WP.AlternativeFunctions
		@rmdir( dirname( $resume ) ); // phpcs:ignore WordPress.PHP.NoSilencedErrors, WordPress.WP.AlternativeFunctions
	}
	$go( $sent ? 'sent' : 'error' );
}
add_action( 'admin_post_nopriv_vf_driver', 'vf_handle_driver' );
add_action( 'admin_post_vf_driver', 'vf_handle_driver' );

/**
 * The driver application email, in the same layout as the quote email. Every value from the form is escaped.
 */
function vf_driver_email_html( $f, $has_resume, $page, $warn = array() ) {
	$e     = function ( $v ) {
		return esc_html( (string) $v );
	};
	$navy  = '#1C2E47';
	$steel = '#5882B6';
	$ink   = '#14202F';
	$muted = '#5D6B7E';
	$line  = '#E3E9F1';
	$font  = 'font-family:Arial,Helvetica,sans-serif;';
	$tel   = preg_replace( '/[^0-9+]/', '', $f['Phone'] );
	$first = trim( strtok( $f['Name'], ' ' ) );
	$mail  = 'mailto:' . $f['Email'] . '?subject=' . rawurlencode( 'Re: Your driver application with Vertex Freight' ) . '&body=' . rawurlencode( 'Hi ' . $first . ",\n\n" );

	$btn = function ( $href, $label, $primary ) use ( $font, $navy ) {
		$style = $primary ? "background:$navy;color:#ffffff;border:2px solid $navy;" : "background:#ffffff;color:$navy;border:2px solid #C5D2E2;";
		return '<a href="' . esc_url( $href, array( 'tel', 'mailto', 'https' ) ) . '" style="' . $style . $font . 'display:inline-block;font-size:15px;font-weight:bold;line-height:20px;padding:11px 18px;border-radius:6px;text-decoration:none;margin:0 8px 8px 0;">' . esc_html( $label ) . '</a>';
	};
	$row = function ( $label, $value, $html = false ) use ( $e, $font, $ink, $muted, $line ) {
		if ( '' === (string) $value ) {
			return '';
		}
		return '<tr><td class="lbl" style="' . $font . "padding:10px 12px 10px 0;border-bottom:1px solid $line;color:$muted;font-size:14px;width:150px;vertical-align:top;\">" . $e( $label ) . '</td>'
			. '<td style="' . $font . "padding:10px 0;border-bottom:1px solid $line;color:$ink;font-size:15px;font-weight:bold;vertical-align:top;\">" . ( $html ? $value : $e( $value ) ) . '</td></tr>';
	};
	$section = function ( $title, $rows ) use ( $font, $steel ) {
		if ( '' === $rows ) {
			return '';
		}
		return '<tr><td class="px" style="padding:22px 32px 0;"><p style="' . $font . "margin:0 0 4px;font-size:13px;font-weight:bold;letter-spacing:.06em;color:$steel;\">" . esc_html( strtoupper( $title ) ) . '</p>'
			. '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' . $rows . '</table></td></tr>';
	};
	$link = function ( $href, $text ) use ( $steel ) {
		return '<a href="' . esc_url( $href, array( 'tel', 'mailto', 'https', 'http' ) ) . '" style="color:' . $steel . ';text-decoration:underline;">' . esc_html( $text ) . '</a>';
	};

	$alert = '';
	if ( $warn ) {
		$alert = '<tr><td class="px" style="padding:20px 32px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td style="' . $font . 'background:#FFF4DC;border:1px solid #F0C36D;border-radius:8px;padding:12px 14px;color:#6B4A0E;font-size:14px;line-height:20px;">'
			. '<strong>This application could be spam.</strong> Check it before replying. Reason: ' . esc_html( implode( ', ', $warn ) ) . '.</td></tr></table></td></tr>';
	}

	$buttons = ( $tel ? $btn( 'tel:' . $tel, 'Call ' . ( $first ? $first : 'applicant' ), true ) : '' ) . $btn( $mail, 'Reply by email', false );

	$applicant = $row( 'Name', $f['Name'] ) . $row( 'Suburb', $f['Suburb'] )
		. $row( 'Phone', $tel ? $link( 'tel:' . $tel, $f['Phone'] ) : '', true )
		. $row( 'Email', $link( 'mailto:' . $f['Email'], $f['Email'] ), true );
	$work      = $row( 'Trucks driven', $f['Trucks driven'] ) . $row( 'Work wanted', $f['Work wanted'] )
		. $row( 'Can start', $f['Can start'] ) . $row( 'Days and shifts', $f['Days and shifts'] )
		. $row( 'Resume', $has_resume ? 'Attached to this email' : 'Not sent' );
	$details   = '<tr><td class="px" style="padding:22px 32px 0;"><p style="' . $font . "margin:0 0 8px;font-size:13px;font-weight:bold;letter-spacing:.06em;color:$steel;\">DRIVING EXPERIENCE</p>"
		. '<div style="' . $font . "font-size:15px;line-height:23px;color:$ink;background:#F7F9FC;border-left:4px solid $steel;border-radius:4px;padding:12px 16px;\">" . nl2br( $e( $f['Driving experience'] ) ) . '</div></td></tr>';

	$intro = $e( $f['Name'] ) . ( $f['Suburb'] ? ' from <strong>' . $e( $f['Suburb'] ) . '</strong>' : '' ) . ' has applied to drive with Vertex Freight.'
		. ( $f['Trucks driven'] ? ' Experience: ' . $e( strtolower( $f['Trucks driven'] ) ) . '.' : '' );

	return vf_email_frame(
		array(
			'title'     => 'New driver application',
			'preheader' => $e( $f['Name'] . ( $f['Suburb'] ? ', ' . $f['Suburb'] : '' ) ) . ' &middot; ' . $e( $f['Phone'] ),
			'kicker'    => 'Website driver application',
			'alert'     => $alert,
			'heading'   => 'New driver application',
			'intro'     => $intro,
			'buttons'   => $buttons,
			'rows'      => $section( 'Applicant', $applicant ) . $section( 'Work', $work ) . $details,
			'footer'    => 'Press Reply to answer ' . $e( $first ? $first : 'the applicant' ) . ' directly. Sent from the driver application form on ' . $link( $page, preg_replace( '~^https?://~', '', untrailingslashit( $page ) ) ) . '.',
		)
	);
}

/**
 * The quote request email, laid out for mail apps (tables and inline styles only).
 * Every value from the form is escaped. $warn holds spam-check reasons when the request looked doubtful.
 */
function vf_quote_email_html( $f, $page, $warn = array() ) {
	$e     = function ( $v ) {
		return esc_html( (string) $v );
	};
	$navy  = '#1C2E47';
	$steel = '#5882B6';
	$ink   = '#14202F';
	$muted = '#5D6B7E';
	$line  = '#E3E9F1';
	$font  = "font-family:Arial,Helvetica,sans-serif;";

	$date = $f['Preferred date'];
	$d    = $date ? DateTime::createFromFormat( 'Y-m-d', $date ) : false;
	if ( $d ) {
		$date = $d->format( 'D j M Y' );
	}
	$tel     = preg_replace( '/[^0-9+]/', '', $f['Phone'] );
	$first   = trim( strtok( $f['Name'], ' ' ) );
	$subject = 'Re: Your transport quote request' . ( $f['Service'] ? ' (' . $f['Service'] . ')' : '' );
	$mailto  = 'mailto:' . $f['Email'] . '?subject=' . rawurlencode( $subject ) . '&body=' . rawurlencode( 'Hi ' . $first . ",\n\n" );
	$route   = '';
	if ( $f['Pickup'] && $f['Delivery'] ) {
		$place = function ( $p ) {
			return false === stripos( $p, 'australia' ) ? $p . ', Australia' : $p;
		};
		$route = 'https://www.google.com/maps/dir/?api=1&origin=' . rawurlencode( $place( $f['Pickup'] ) ) . '&destination=' . rawurlencode( $place( $f['Delivery'] ) );
	}

	$btn = function ( $href, $label, $primary ) use ( $font, $navy ) {
		$style = $primary ? "background:$navy;color:#ffffff;border:2px solid $navy;" : "background:#ffffff;color:$navy;border:2px solid #C5D2E2;";
		return '<a href="' . esc_url( $href, array( 'tel', 'mailto', 'https' ) ) . '" style="' . $style . $font . 'display:inline-block;font-size:15px;font-weight:bold;line-height:20px;padding:11px 18px;border-radius:6px;text-decoration:none;margin:0 8px 8px 0;">' . esc_html( $label ) . '</a>';
	};
	$row = function ( $label, $value, $html = false ) use ( $e, $font, $ink, $muted, $line ) {
		if ( '' === (string) $value ) {
			return '';
		}
		return '<tr><td class="lbl" style="' . $font . "padding:10px 12px 10px 0;border-bottom:1px solid $line;color:$muted;font-size:14px;width:150px;vertical-align:top;\">" . $e( $label ) . '</td>'
			. '<td style="' . $font . "padding:10px 0;border-bottom:1px solid $line;color:$ink;font-size:15px;font-weight:bold;vertical-align:top;\">" . ( $html ? $value : $e( $value ) ) . '</td></tr>';
	};
	$section = function ( $title, $rows ) use ( $font, $steel ) {
		if ( '' === $rows ) {
			return '';
		}
		return '<tr><td class="px" style="padding:22px 32px 0;"><p style="' . $font . "margin:0 0 4px;font-size:13px;font-weight:bold;letter-spacing:.06em;color:$steel;\">" . esc_html( strtoupper( $title ) ) . '</p>'
			. '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' . $rows . '</table></td></tr>';
	};
	$link = function ( $href, $text ) use ( $steel ) {
		return '<a href="' . esc_url( $href, array( 'tel', 'mailto', 'https', 'http' ) ) . '" style="color:' . $steel . ';text-decoration:underline;">' . esc_html( $text ) . '</a>';
	};

	// Freight details keep their line breaks. Only links back to this website (such as a shared load plan) are made clickable.
	$freight = nl2br( esc_html( $f['Freight details'] ) );
	$host    = preg_quote( (string) wp_parse_url( home_url(), PHP_URL_HOST ), '~' );
	$freight = preg_replace_callback(
		'~https?://(?:www\.)?' . $host . '[^\s<]*~i',
		function ( $m ) use ( $steel ) {
			$url  = html_entity_decode( $m[0] );
			$text = false !== strpos( $url, '#plan=' ) ? 'Open the load plan' : $m[0];
			return '<a href="' . esc_url( $url ) . '" style="color:' . $steel . ';font-weight:bold;">' . ( false !== strpos( $url, '#plan=' ) ? esc_html( $text ) : $text ) . '</a>';
		},
		$freight
	);

	$alert = '';
	if ( $warn ) {
		$alert = '<tr><td class="px" style="padding:20px 32px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td style="' . $font . 'background:#FFF4DC;border:1px solid #F0C36D;border-radius:8px;padding:12px 14px;color:#6B4A0E;font-size:14px;line-height:20px;">'
			. '<strong>This request could be spam.</strong> Check it before replying. Reason: ' . esc_html( implode( ', ', $warn ) ) . '.</td></tr></table></td></tr>';
	}

	$buttons = ( $tel ? $btn( 'tel:' . $tel, 'Call ' . ( $first ? $first : 'customer' ), true ) : '' )
		. $btn( $mailto, 'Reply by email', false )
		. ( $route ? $btn( $route, 'Route in Google Maps', false ) : '' );

	$route_block = '';
	if ( $f['Pickup'] || $f['Delivery'] ) {
		$cell = function ( $label, $value ) use ( $e, $font, $ink, $muted ) {
			return '<td class="rc" width="50%" style="' . $font . 'vertical-align:top;padding:14px 16px;"><p style="margin:0 0 4px;font-size:13px;color:' . $muted . ';">' . $label . '</p>'
				. '<p style="margin:0;font-size:17px;line-height:23px;font-weight:bold;color:' . $ink . ';">' . ( '' !== $value ? $e( $value ) : '<span style="color:' . $muted . ';font-weight:normal;">Not given</span>' ) . '</p></td>';
		};
		$route_block = '<tr><td class="px" style="padding:22px 32px 0;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#F1F5FA;border-radius:8px;"><tr>'
			. $cell( 'Pickup', $f['Pickup'] ) . $cell( 'Delivery', $f['Delivery'] ) . '</tr></table></td></tr>';
	}

	$customer = $row( 'Name', $f['Name'] ) . $row( 'Company', $f['Company'] )
		. $row( 'Phone', $tel ? $link( 'tel:' . $tel, $f['Phone'] ) : '', true )
		. $row( 'Email', $link( 'mailto:' . $f['Email'], $f['Email'] ), true );
	$job      = $row( 'Service', $f['Service'] ) . $row( 'Combination', $f['Combination'] ) . $row( 'Trailer', $f['Trailer'] )
		. $row( 'Preferred date', $date ) . $row( 'Approx. weight', $f['Approx. weight'] );
	$details  = '' !== $f['Freight details']
		? '<tr><td class="px" style="padding:22px 32px 0;"><p style="' . $font . "margin:0 0 8px;font-size:13px;font-weight:bold;letter-spacing:.06em;color:$steel;\">WHAT THEY ARE MOVING</p>"
			. '<div style="' . $font . "font-size:15px;line-height:23px;color:$ink;background:#F7F9FC;border-left:4px solid $steel;border-radius:4px;padding:12px 16px;\">" . $freight . '</div></td></tr>'
		: '';

	$intro = sprintf( '%s %s', $e( $f['Name'] ), $f['Company'] ? 'from ' . $e( $f['Company'] ) . ' ' : '' ) . 'would like a quote' . ( $f['Service'] ? ' for <strong>' . $e( strtolower( $f['Service'] ) ) . '</strong>' : '' ) . '.';

	return vf_email_frame(
		array(
			'title'     => 'New quote request',
			'preheader' => $e( trim( $f['Pickup'] . ( $f['Pickup'] && $f['Delivery'] ? ' to ' : '' ) . $f['Delivery'] ) ?: 'New quote request' ) . ' &middot; ' . $e( $f['Phone'] ),
			'kicker'    => 'Website quote request',
			'alert'     => $alert,
			'heading'   => 'New quote request',
			'intro'     => $intro,
			'buttons'   => $buttons,
			'rows'      => $route_block . $section( 'Customer', $customer ) . $section( 'The job', $job ) . $details,
			'footer'    => 'Press Reply to answer ' . $e( $first ? $first : 'the customer' ) . ' directly. Sent from the quote form on ' . $link( $page, preg_replace( '~^https?://~', '', untrailingslashit( $page ) ) ) . '.',
		)
	);
}

/**
 * The branded email layout shared by the quote and driver application emails (tables and inline styles only).
 * Every value in $a must already be escaped HTML.
 */
function vf_email_frame( $a ) {
	$navy  = '#1C2E47';
	$ink   = '#14202F';
	$muted = '#5D6B7E';
	$font  = 'font-family:Arial,Helvetica,sans-serif;';
	$logo  = get_template_directory_uri() . '/assets/vertex-freight-logo-white.png';
	return '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><title>' . esc_html( $a['title'] ) . '</title>'
		. '<style>@media (max-width:520px){.px{padding-left:20px!important;padding-right:20px!important}.lbl{width:105px!important}.rc{display:block!important;width:auto!important}.hd-r{display:none!important}}</style></head>'
		. '<body style="margin:0;padding:0;background:#E9EEF4;">'
		. '<div style="display:none;max-height:0;overflow:hidden;">' . $a['preheader'] . '</div>'
		. '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#E9EEF4;"><tr><td align="center" style="padding:24px 12px;">'
		. '<!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->'
		. '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;max-width:600px;background:#ffffff;border-radius:10px;overflow:hidden;">'
		. '<tr><td class="px" style="background:' . $navy . ';padding:22px 32px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
		. '<td style="vertical-align:middle;"><img src="' . esc_url( $logo ) . '" width="150" height="55" alt="Vertex Freight" style="display:block;border:0;width:150px;height:auto;color:#ffffff;font-family:Arial,Helvetica,sans-serif;font-size:22px;font-weight:bold;"></td>'
		. '<td class="hd-r" align="right" style="' . $font . 'vertical-align:middle;color:#A9C6EA;font-size:13px;line-height:18px;">' . esc_html( $a['kicker'] ) . '<br>' . esc_html( wp_date( 'D j M Y, g:i a' ) ) . '</td>'
		. '</tr></table></td></tr>'
		. $a['alert']
		. '<tr><td class="px" style="padding:28px 32px 0;"><h1 style="' . $font . "margin:0 0 8px;font-size:24px;line-height:30px;color:$ink;\">" . esc_html( $a['heading'] ) . '</h1>'
		. '<p style="' . $font . "margin:0 0 18px;font-size:16px;line-height:24px;color:$muted;\">" . $a['intro'] . '</p>' . $a['buttons'] . '</td></tr>'
		. $a['rows']
		. '<tr><td class="px" style="' . $font . "padding:26px 32px 28px;font-size:13px;line-height:19px;color:$muted;\">"
		. $a['footer'] . '</td></tr>'
		. '</table><!--[if mso]></td></tr></table><![endif]-->'
		. '<p style="' . $font . 'margin:14px 0 0;font-size:12px;color:#7F8DA0;">Vertex Freight Pty Ltd &middot; ABN ' . esc_html( VF_ABN ) . ' &middot; ' . esc_html( VF_PHONE ) . '</p>'
		. '</td></tr></table></body></html>';
}

function vf_client_ip() {
	$ip = isset( $_SERVER['REMOTE_ADDR'] ) ? sanitize_text_field( wp_unslash( $_SERVER['REMOTE_ADDR'] ) ) : '';
	return filter_var( $ip, FILTER_VALIDATE_IP ) ? $ip : '0.0.0.0';
}

/**
 * Scores a form message for spam. 0 is clean; 2 to 3 is sent with a warning; 4 or more is blocked.
 * $text_keys are the free-text fields checked for sales pitches; $content_keys are the ones sent to Akismet.
 * Both default to the quote form's fields.
 */
function vf_spam_score( $fields, $ip, $permalink, &$reasons, $text_keys = null, $content_keys = null ) {
	$score = 0;
	$all   = implode( ' ', $fields );
	$pick  = function ( $keys, $sep ) use ( $fields ) {
		$out = array();
		foreach ( $keys as $k ) {
			$out[] = isset( $fields[ $k ] ) ? (string) $fields[ $k ] : '';
		}
		return implode( $sep, $out );
	};
	$text  = strtolower( $pick( $text_keys ? $text_keys : array( 'Name', 'Company', 'Pickup', 'Delivery', 'Freight details' ), ' ' ) );

	// Links, not counting links back to this website (for example a shared load plan).
	$links  = preg_match_all( '~(https?://|www\.)~i', $all );
	$links -= preg_match_all( '~https?://(www\.)?' . preg_quote( (string) wp_parse_url( home_url(), PHP_URL_HOST ), '~' ) . '~i', $all );
	if ( $links >= 2 ) {
		$score    += 4;
		$reasons[] = 'several links';
	} elseif ( 1 === $links ) {
		$score    += 1;
		$reasons[] = 'a link';
	}

	// Sales pitches for marketing, websites, finance and similar.
	$phrases = array( 'seo', 'search engine', 'backlink', 'guest post', 'web design', 'website design', 'redesign your website', 'web development',
		'app development', 'digital marketing', 'marketing agency', 'marketing services', 'social media marketing', 'social media management',
		'lead generation', 'more leads', 'qualified leads', 'first page of google', 'google ranking', 'rank higher', 'rankings', 'website traffic',
		'boost your traffic', 'increase your sales', 'grow your business', 'virtual assistant', 'outsourc', 'offshore team', 'business loan',
		'merchant cash', 'funding approval', 'crypto', 'bitcoin', 'forex', 'casino', 'betting', 'viagra', 'dating site', 'unsubscribe',
		'opt out', 'special offer', 'free trial', 'free audit', 'free consultation', 'domain name', 'web hosting', 'chatbot', 'explainer video',
		'video marketing', 'press release', 'directory listing', 'google maps listing', 'google business profile', 'reviews for your business' );
	$hits    = array();
	foreach ( $phrases as $phrase ) {
		if ( preg_match( '/\b' . preg_quote( $phrase, '/' ) . '/i', $text ) ) {
			$hits[] = $phrase;
		}
	}
	if ( count( $hits ) >= 2 ) {
		$score    += 4;
		$reasons[] = 'sales pitch wording (' . implode( ', ', array_slice( $hits, 0, 4 ) ) . ')';
	} elseif ( 1 === count( $hits ) ) {
		$score    += 2;
		$reasons[] = 'sales pitch wording (' . $hits[0] . ')';
	}

	if ( preg_match( '/[\p{Cyrillic}\p{Han}\p{Hangul}]/u', $all ) ) {
		$score    += 3;
		$reasons[] = 'foreign-script text';
	}
	if ( preg_match( '/\d|https?:|www\./i', $fields['Name'] ) || mb_strlen( $fields['Name'] ) > 60 ) {
		$score    += 2;
		$reasons[] = 'unusual name';
	}
	$digits = strlen( preg_replace( '/\D/', '', $fields['Phone'] ) );
	if ( $digits < 8 || $digits > 15 ) {
		$score    += 2;
		$reasons[] = 'unusual phone number';
	}
	$domain = strtolower( substr( strrchr( $fields['Email'], '@' ), 1 ) );
	if ( in_array( $domain, array( 'mailinator.com', 'guerrillamail.com', '10minutemail.com', 'tempmail.com', 'temp-mail.org', 'yopmail.com', 'trashmail.com', 'sharklasers.com', 'getnada.com', 'dispostable.com' ), true ) ) {
		$score    += 2;
		$reasons[] = 'throwaway email address';
	}
	// phpcs:ignore WordPress.Security.NonceVerification.Missing -- set by site.js; most bots don't run scripts.
	if ( empty( $_POST['vf_js'] ) ) {
		$score    += 1;
		$reasons[] = 'sent without JavaScript';
	}

	// Akismet, when it's active on the site.
	if ( class_exists( 'Akismet' ) && method_exists( 'Akismet', 'http_post' ) && method_exists( 'Akismet', 'get_api_key' ) && Akismet::get_api_key() ) {
		try {
			$query = http_build_query(
				array(
					'blog'                 => home_url(),
					'user_ip'              => $ip,
					'user_agent'           => isset( $_SERVER['HTTP_USER_AGENT'] ) ? sanitize_text_field( wp_unslash( $_SERVER['HTTP_USER_AGENT'] ) ) : '',
					'referrer'             => isset( $_SERVER['HTTP_REFERER'] ) ? esc_url_raw( wp_unslash( $_SERVER['HTTP_REFERER'] ) ) : '',
					'permalink'            => $permalink,
					'comment_type'         => 'contact-form',
					'comment_author'       => $fields['Name'],
					'comment_author_email' => $fields['Email'],
					'comment_content'      => trim( $pick( $content_keys ? $content_keys : array( 'Company', 'Freight details' ), "\n" ) ),
					'blog_lang'            => get_locale(),
					'blog_charset'         => get_option( 'blog_charset' ),
				)
			);
			$res = Akismet::http_post( $query, 'comment-check' );
			if ( is_array( $res ) && isset( $res[1] ) && 'true' === trim( (string) $res[1] ) ) {
				$score    += 5;
				$reasons[] = 'Akismet spam check';
			}
		} catch ( Throwable $e ) {
			unset( $e ); // Akismet unavailable: rely on the other checks.
		}
	}
	return $score;
}

/**
 * Keeps the last 50 blocked requests so a real one blocked by mistake can still be found.
 */
function vf_log_blocked( $reason, $score, $fields ) {
	$log = get_option( 'vf_blocked_quotes', array() );
	if ( ! is_array( $log ) ) {
		$log = array();
	}
	array_unshift(
		$log,
		array(
			'time'    => time(),
			'reason'  => (string) $reason,
			'score'   => (int) $score,
			'fields'  => array_map(
				function ( $v ) {
					return mb_substr( (string) $v, 0, 1000 );
				},
				array_filter( (array) $fields, 'strlen' )
			),
		)
	);
	update_option( 'vf_blocked_quotes', array_slice( $log, 0, 50 ), false );
}

function vf_blocked_admin_menu() {
	add_management_page( 'Blocked quote requests', 'Blocked quotes', 'manage_options', 'vf-blocked-quotes', 'vf_blocked_admin_page' );
}
add_action( 'admin_menu', 'vf_blocked_admin_menu' );

function vf_blocked_admin_page() {
	if ( ! current_user_can( 'manage_options' ) ) {
		return;
	}
	if ( isset( $_POST['vf_clear_blocked'] ) && check_admin_referer( 'vf_clear_blocked' ) ) {
		delete_option( 'vf_blocked_quotes' );
	}
	$log = get_option( 'vf_blocked_quotes', array() );
	echo '<div class="wrap"><h1>Blocked quote requests</h1><p>Quote form and driver application messages the website treated as spam and did not email to you. The last 50 are kept here in case a real enquiry was caught by mistake.</p>';
	if ( empty( $log ) ) {
		echo '<p><strong>Nothing has been blocked.</strong></p></div>';
		return;
	}
	echo '<table class="widefat striped"><thead><tr><th>When</th><th>Why</th><th>Details</th></tr></thead><tbody>';
	foreach ( $log as $row ) {
		$details = '';
		foreach ( (array) $row['fields'] as $k => $v ) {
			$details .= '<strong>' . esc_html( $k ) . ':</strong> ' . nl2br( esc_html( $v ) ) . '<br>';
		}
		echo '<tr><td>' . esc_html( wp_date( 'j M Y, g:i a', (int) $row['time'] ) ) . '</td><td>' . esc_html( $row['reason'] ) . '</td><td>' . $details . '</td></tr>'; // phpcs:ignore WordPress.Security.EscapeOutput.OutputNotEscaped -- escaped above.
	}
	echo '</tbody></table><form method="post" style="margin-top:16px">';
	wp_nonce_field( 'vf_clear_blocked' );
	echo '<button class="button" type="submit" name="vf_clear_blocked" value="1">Clear the list</button></form></div>';
}
add_action( 'admin_post_vf_quote', 'vf_handle_quote' );
